//! Reads a compiled library with the types of the released app, file by file, as its web client does
//! (`crates/web/src/library.rs` in Cast Iron), and fails when one of them is refused.
//!
//! An app that has not updated itself yet can still download the newest library, when both have the
//! same `SCHEMA_VERSION`. The other checks here use the app's `main`, so they do not see that case.
//!
//! - A file is refused: exit code 1. The app would call the library corrupt.
//! - The library has a higher schema than the released app: nothing to read. That app refuses the
//!   library as a whole and asks for an app update.
//! - Every file is read, but the layout of a statistic loses or mislabels a value: a warning, because
//!   the app can have the fix on `main` already.
//!
//! It covers the current release only, not the versions before it. It reads the plain copy that the
//! compiler leaves beside each compressed file, so it does not test the download or the decompression,
//! and it does not draw a page.

use cast_iron_schema::compact::{PackedLists, CATALOG_FILE};
use cast_iron_schema::manifest_check::validate_manifest;
use cast_iron_schema::*;
use serde::de::DeserializeOwned;
use std::{fs, path::Path, process::ExitCode};

fn json<T: DeserializeOwned>(bytes: &[u8]) -> Result<T, String> {
    serde_json::from_slice(bytes).map_err(|e| e.to_string())
}

/// `Ok(false)` for a file that the released app does not know and so never reads.
fn read(name: &str, bytes: &[u8], faults: &mut Vec<String>, shards: &mut Vec<String>) -> Result<bool, String> {
    match name {
        CATALOG_FILE => shards.extend(Catalog::decode_binary(bytes)?.entries.into_iter().map(|e| e.shard)),
        "search.bin" => {
            cast_iron_search::SearchIndex::from_bytes(bytes).map_err(|e| format!("{e:?}"))?;
        }
        ALIASES_FILE => json::<AliasIndex>(bytes)?.validate()?,
        BACKLINKS_FILE => json::<BacklinkIndex>(bytes)?.validate()?,
        SPELL_LISTS_FILE => drop(json::<PackedLists>(bytes)?.unpack()?),
        RELATIONS_FILE => drop(json::<RelationIndex>(bytes)?),
        BOOKS_FILE => drop(json::<BookIndex>(bytes)?),
        LEGACY_SECTIONS_FILE => drop(json::<LegacySections>(bytes)?),
        OPTION_GROUPS_FILE => drop(json::<OptionGroupIndex>(bytes)?),
        FEAT_PREREQUISITES_FILE => drop(json::<FeatPrerequisites>(bytes)?),
        FAVORED_CLASS_OPTIONS_FILE => drop(json::<FavoredClassOptions>(bytes)?),
        TRADES_FILE => drop(json::<TradeIndex>(bytes)?),
        "legal.json" => drop(json::<LegalNotices>(bytes)?),
        "coverage.json" => drop(json::<CoverageReport>(bytes)?),
        _ if name.starts_with("entries/") => {
            for entry in json::<Vec<RuleEntry>>(bytes)? {
                let found = stat_layout::faults(&entry.body);
                faults.extend(found.into_iter().map(|fault| format!("{}: {fault}", entry.id)));
            }
        }
        _ if name.starts_with("backlinks/") => drop(json::<Vec<BacklinkTarget>>(bytes)?),
        _ => return Ok(false),
    }
    Ok(true)
}

/// Why the run fails: the released app refuses the library, or there is nothing to judge.
enum Failure {
    Refused(String),
    NotChecked(String),
}

fn run(content: &Path) -> Result<String, Failure> {
    use Failure::{NotChecked, Refused};
    let path = content.join("manifest.json");
    let bytes = fs::read(&path).map_err(|e| NotChecked(format!("{}: {e}", path.display())))?;
    let newer = json::<serde_json::Value>(&bytes).map_err(NotChecked)?["schema_version"].as_u64();
    if newer.is_some_and(|version| version > u64::from(SCHEMA_VERSION)) {
        return Ok(format!(
            "::notice::The library has schema {}, the released app reads up to {SCHEMA_VERSION} and refuses it.",
            newer.unwrap_or_default()
        ));
    }
    let manifest: ContentManifest = json(&bytes).map_err(|e| Refused(format!("manifest.json: {e}")))?;
    validate_manifest(&manifest).map_err(|e| Refused(format!("manifest.json: {e:?}")))?;
    let prefix = format!("{}/", manifest.content_version);
    let (mut known, mut unknown, mut faults, mut refused) = (0, Vec::new(), Vec::new(), Vec::new());
    let (mut shards, mut read_names) = (Vec::new(), Vec::new());
    for file in &manifest.files {
        // The compiler leaves the plain file beside the compressed one.
        let path = file.logical_path();
        let name = path.strip_prefix(&prefix).unwrap_or(path);
        let bytes = fs::read(content.join(path)).map_err(|e| NotChecked(format!("{path}: {e}")))?;
        if file.gzip.as_ref().is_some_and(|plain| plain.bytes != bytes.len() as u64) {
            return Err(NotChecked(format!("{path}: the plain copy has another length than the manifest says")));
        }
        match read(name, &bytes, &mut faults, &mut shards) {
            Ok(true) => {
                known += 1;
                read_names.push(name);
            }
            Ok(false) => unknown.push(name.to_string()),
            Err(e) => refused.push(format!("{name}: {e}")),
        }
    }
    if !refused.is_empty() {
        return Err(Refused(refused.join("; ")));
    }
    // The app finds an entry by the path in the catalog.
    if let Some(shard) = shards.iter().find(|shard| {
        !read_names.contains(&shard.strip_prefix(&prefix).unwrap_or(shard))
    }) {
        return Err(Refused(format!("{shard}: the catalog names it, and it was not read as entries")));
    }
    for fault in &faults {
        println!("{fault}");
    }
    if !faults.is_empty() {
        println!("::warning::The released app lays out {} statistics wrongly (listed above).", faults.len());
    }
    Ok(format!(
        "The released app reads this library: {known} files of schema {}, {} files it does not know: {unknown:?}",
        manifest.schema_version,
        unknown.len()
    ))
}

fn main() -> ExitCode {
    let Some(content) = std::env::args_os().nth(1) else {
        eprintln!("usage: released-reader <content dir>");
        return ExitCode::from(2);
    };
    match run(Path::new(&content)) {
        Ok(line) => {
            println!("{line}");
            ExitCode::SUCCESS
        }
        Err(failure) => {
            let (what, error) = match failure {
                Failure::Refused(error) => ("The released app cannot read this library.", error),
                Failure::NotChecked(error) => ("The library could not be checked.", error),
            };
            println!("::error::{what} {}", error.replace('%', "%25").replace('\n', " "));
            ExitCode::FAILURE
        }
    }
}
