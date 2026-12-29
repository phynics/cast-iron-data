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

use cast_iron_schema::access::{AccessIndex, ACCESS_FILE};
use cast_iron_schema::forms::{AnimalForm, FORMS_FILE};
use cast_iron_schema::race::{RaceFactsIndex, RACE_FACTS_FILE};
use cast_iron_schema::rule_lists::{RuleLists, RULE_LISTS_FILE};
use cast_iron_schema::stat_terms::{StatTexts, STAT_TERMS_FILE};
use cast_iron_schema::compact::{PackedLists, CATALOG_FILE};
use cast_iron_schema::manifest_check::validate_manifest;
use cast_iron_schema::*;
use serde::de::DeserializeOwned;
use std::{fs, path::Path, process::ExitCode};

fn json<T: DeserializeOwned>(bytes: &[u8]) -> Result<T, String> {
    serde_json::from_slice(bytes).map_err(|e| e.to_string())
}

#[derive(Default)]
struct Checks {
    faults: Vec<String>,
    shards: Vec<String>,
    last_printing: Option<u32>,
}

impl Checks {
    fn check_shards(&self, read_names: &[&str]) -> Result<(), String> {
        for shard in &self.shards {
            // The client prepends the version directory to this exact relative path.
            if !shard.starts_with("entries/") || !read_names.contains(&shard.as_str()) {
                return Err(format!("{shard}: the catalog names it, and it was not read as entries"));
            }
        }
        Ok(())
    }

    // There is one shard reference per catalog entry. The manifest may list
    // printings first, so check the largest reference only after reading both.
    fn check_printings(&self) -> Result<(), String> {
        if let Some(index) = self.last_printing {
            if index as usize >= self.shards.len() {
                return Err(format!("printings.json: missing catalog entry {index}"));
            }
        }
        Ok(())
    }
}

/// Return false for an unclassified file. The caller reports a gap in the
/// checker separately from a file that the released reader would refuse.
fn read(name: &str, bytes: &[u8], checks: &mut Checks) -> Result<bool, String> {
    match name {
        CATALOG_FILE => checks.shards.extend(Catalog::decode_binary(bytes)?.entries.into_iter().map(|e| e.shard)),
        "printings.json" => {
            // The wasm32 reader decodes triples of usize. Only the first
            // column is dereferenced by the reader.
            let rows: Vec<[u32; 3]> = json(bytes)?;
            checks.last_printing = rows.iter().map(|row| row[0]).max();
        }
        FORMS_FILE => drop(json::<Vec<AnimalForm>>(bytes)?),
        RACE_FACTS_FILE => drop(json::<RaceFactsIndex>(bytes)?),
        RULE_LISTS_FILE => drop(json::<RuleLists>(bytes)?),
        STAT_TERMS_FILE => drop(json::<StatTexts>(bytes)?),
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
        REPLACES_FILE => drop(json::<ReplacesIndex>(bytes)?),
        TRADES_FILE => drop(json::<TradeIndex>(bytes)?),
        "legal.json" => drop(json::<LegalNotices>(bytes)?),
        "coverage.json" => drop(json::<CoverageReport>(bytes)?),
        _ if name.starts_with("entries/") => {
            for entry in json::<Vec<RuleEntry>>(bytes)? {
                let found = stat_layout::faults(&entry.body);
                checks.faults.extend(found.into_iter().map(|fault| format!("{}: {fault}", entry.id)));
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
    let mut checks = Checks::default();
    let (mut read_names, mut unknown, mut refused) = (Vec::new(), Vec::new(), Vec::new());
    for file in &manifest.files {
        // The compiler leaves the plain file beside the compressed one.
        let path = file.logical_path();
        let name = path.strip_prefix(&prefix).unwrap_or(path);
        let bytes = fs::read(content.join(path)).map_err(|e| NotChecked(format!("{path}: {e}")))?;
        if file.gzip.as_ref().is_some_and(|plain| plain.bytes != bytes.len() as u64) {
            return Err(NotChecked(format!("{path}: the plain copy has another length than the manifest says")));
        }
        // The compiler writes access marks. The release defines their type
        // but does not load them, so this is a separate schema check.
        if name == ACCESS_FILE {
            json::<AccessIndex>(&bytes).map_err(|e| NotChecked(format!("{name}: {e}")))?;
            continue;
        }
        match read(name, &bytes, &mut checks) {
            Ok(true) => read_names.push(name),
            Ok(false) => unknown.push(name.to_string()),
            Err(e) => refused.push(format!("{name}: {e}")),
        }
    }
    if !refused.is_empty() {
        return Err(Refused(refused.join("; ")));
    }
    if !unknown.is_empty() {
        return Err(NotChecked(format!("Classify these files in scripts/released-reader: {unknown:?}")));
    }
    checks.check_printings().map_err(Refused)?;
    checks.check_shards(&read_names).map_err(Refused)?;
    let faults = checks.faults;
    for fault in &faults {
        println!("{fault}");
    }
    if !faults.is_empty() {
        println!("::warning::The released app lays out {} statistics wrongly (listed above).", faults.len());
    }
    Ok(format!(
        "The released reader checked {} app files of schema {}. No unclassified files.",
        read_names.len(),
        manifest.schema_version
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

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn optional_files_use_the_released_types() {
        for (name, input) in [
            (FORMS_FILE, "[]"),
            (RACE_FACTS_FILE, r#"{"races":[]}"#),
            (RULE_LISTS_FILE, "{}"),
            (STAT_TERMS_FILE, r#"{"terms":[]}"#),
            ("printings.json", "[]"),
        ] {
            let mut checks = Checks::default();
            assert!(read(name, input.as_bytes(), &mut checks).unwrap(), "{name}");
            assert!(read(name, b"false", &mut checks).is_err(), "{name}");
        }
    }

    #[test]
    fn an_entry_must_resolve_to_a_read_entry_shard() {
        let mut checks = Checks::default();
        let names = ["entries/one", "printings.json"];
        checks.shards.push("entries/one".into());
        checks.check_shards(&names).unwrap();
        checks.shards[0] = "entries/missing".into();
        assert!(checks.check_shards(&names).is_err());
        checks.shards[0] = "v1/entries/one".into();
        assert!(checks.check_shards(&names).is_err());
        checks.shards[0] = "printings.json".into();
        assert!(checks.check_shards(&names).is_err());
    }

    #[test]
    fn references_are_checked_against_the_catalog_regardless_of_file_order() {
        let mut checks = Checks::default();
        checks.check_printings().unwrap(); // No optional file.
        read("printings.json", b"[[1,50,100],[0,5,10]]", &mut checks).unwrap();
        checks.shards.push("entries/one".to_string());
        assert!(checks.check_printings().is_err());
        checks.shards.push("entries/one".to_string());
        checks.check_printings().unwrap();
        assert!(read("printings.json", b"[[0,1]]", &mut checks).is_err());
        assert!(read("printings.json", b"[[0,1,4294967296]]", &mut checks).is_err());
    }
}
