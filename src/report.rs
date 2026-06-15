use crate::scanner::{ScanResult, ScanStatus};
use std::fs::File;
use std::io::Write;
use std::path::Path;

pub fn generate_csv_report(results: &[ScanResult], path: &Path) -> Result<(), std::io::Error> {
    if let Some(parent) = path.parent() {
        std::fs::create_dir_all(parent)?;
    }

    let mut file = File::create(path)?;
    writeln!(file, "path,sha256,status,label")?;

    for result in results {
        let sha256 = result.sha256.as_deref().unwrap_or("");
        let (status, label) = match &result.status {
            ScanStatus::Clean => ("CLEAN", String::new()),
            ScanStatus::Match(lbl) => ("MATCH", lbl.clone()),
            ScanStatus::Error(_) => ("ERROR", String::new()),
        };
        writeln!(file, "{},{},{},{}", result.path, sha256, status, label)?;
    }

    Ok(())
}

pub fn print_summary(results: &[ScanResult], ioc_count: usize, invalid_ioc: usize) {
    let files_scanned = results.len();
    let matches = results
        .iter()
        .filter(|r| matches!(r.status, ScanStatus::Match(_)))
        .count();
    let errors = results
        .iter()
        .filter(|r| matches!(r.status, ScanStatus::Error(_)))
        .count();

    println!("TP2 File Integrity Checker and IOC Matcher");
    println!("Summary:");
    println!("* Files scanned: {}", files_scanned);
    println!("* IOC entries loaded: {}", ioc_count);
    println!("* Invalid IOC lines: {}", invalid_ioc);
    println!("* Matches found: {}", matches);
    println!("* Errors: {}", errors);

    if matches > 0 {
        println!("\nMatches:");
        for result in results {
            if let ScanStatus::Match(label) = &result.status {
                println!("  [ALERT] {}", result.path);
                if let Some(ref hash) = result.sha256 {
                    println!("    SHA-256: {}", hash);
                }
                println!("    IOC label: {}", label);
            }
        }
    }
}
