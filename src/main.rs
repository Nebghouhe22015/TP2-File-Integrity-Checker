mod hashing;
mod ioc;
mod report;
mod scanner;

use std::env;
use std::path::Path;

fn print_usage() {
    eprintln!(
        "Usage:\ntp2_integrity_checker --target <FILE_OR_DIRECTORY> --ioc <IOC_FILE> --report <REPORT_FILE>"
    );
}

fn parse_args() -> Option<(String, String, String)> {
    let args: Vec<String> = env::args().collect();
    let mut target = None;
    let mut ioc = None;
    let mut report = None;

    let mut i = 1;
    while i < args.len() {
        match args[i].as_str() {
            "--target" => {
                i += 1;
                target = args.get(i).cloned();
            }
            "--ioc" => {
                i += 1;
                ioc = args.get(i).cloned();
            }
            "--report" => {
                i += 1;
                report = args.get(i).cloned();
            }
            _ => {}
        }
        i += 1;
    }

    match (target, ioc, report) {
        (Some(t), Some(i), Some(r)) => Some((t, i, r)),
        _ => None,
    }
}

fn main() {
    let (target_path, ioc_path, report_path) = match parse_args() {
        Some(args) => args,
        None => {
            print_usage();
            std::process::exit(1);
        }
    };

    let target = Path::new(&target_path);
    let ioc_file = Path::new(&ioc_path);
    let report_file = Path::new(&report_path);

    if !target.exists() {
        eprintln!("Error: target '{}' does not exist", target_path);
        std::process::exit(1);
    }

    if !ioc_file.exists() {
        eprintln!("Error: IOC file '{}' does not exist", ioc_path);
        std::process::exit(1);
    }

    let (ioc_entries, invalid_ioc) = match ioc::load_iocs(ioc_file) {
        Ok(result) => result,
        Err(e) => {
            eprintln!("Error reading IOC file '{}': {}", ioc_path, e);
            std::process::exit(1);
        }
    };

    println!("TP2 File Integrity Checker and IOC Matcher");
    println!("Target: {}", target_path);
    println!("IOC file: {}", ioc_path);
    println!("Report: {}", report_path);

    let results = scanner::scan_target(target, &ioc_entries);

    report::print_summary(&results, ioc_entries.len(), invalid_ioc);

    if let Err(e) = report::generate_csv_report(&results, report_file) {
        eprintln!("Error writing report to '{}': {}", report_path, e);
        std::process::exit(1);
    }

    println!("\nCSV report written to {}", report_path);
}
