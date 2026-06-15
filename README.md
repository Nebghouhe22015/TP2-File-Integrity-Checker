# TP2 - File Integrity Checker and IOC Matcher

A Rust command-line tool that scans files, calculates SHA-256 hashes, matches them against a list of Indicators of Compromise (IOCs), and generates a CSV report.

## Requirements

- Docker Compose (recommended) or Rust toolchain 1.96+

## Usage

```bash
cargo run -- --target <FILE_OR_DIRECTORY> --ioc <IOC_FILE> --report <REPORT_FILE>
```

### Example

```bash
cargo run -- --target samples/files --ioc samples/iocs.txt --report reports/scan_report.csv
```

## Project structure

```
tp2_integrity_checker/
├── Cargo.toml
├── README.md
├── src/
│   ├── main.rs       # CLI argument parsing and orchestration
│   ├── hashing.rs    # SHA-256 hashing
│   ├── ioc.rs        # IOC file parsing and validation
│   ├── scanner.rs    # File/directory scanning and matching
│   └── report.rs     # CSV report generation and terminal output
├── samples/
│   ├── files/        # Test files
│   └── iocs.txt      # IOC list
├── reports/          # Generated CSV reports
└── report/           # PDF report
```

## Features

- SHA-256 hashing with chunked file reading
- IOC file parsing with comment/empty line/invalid line handling
- File or directory scanning
- CSV report generation
- Clear terminal summary with match alerts

## Tests

```bash
cargo test
```

## Lint

```bash
cargo clippy -- -D warnings
```
