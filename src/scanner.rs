use crate::hashing::hash_file_sha256;
use crate::ioc::IocEntry;
use std::collections::HashMap;
use std::path::Path;

#[derive(Debug, Clone, PartialEq, Eq)]
pub enum ScanStatus {
    Clean,
    Match(String),
    Error(String),
}

#[derive(Debug, Clone, PartialEq, Eq)]
pub struct ScanResult {
    pub path: String,
    pub sha256: Option<String>,
    pub status: ScanStatus,
}

pub fn scan_target(target: &Path, iocs: &[IocEntry]) -> Vec<ScanResult> {
    let ioc_map: HashMap<&str, &str> = iocs
        .iter()
        .map(|entry| (entry.hash.as_str(), entry.label.as_str()))
        .collect();

    let mut results = Vec::new();

    if target.is_file() {
        results.push(scan_single_file(target, &ioc_map));
    } else if target.is_dir() {
        if let Ok(entries) = std::fs::read_dir(target) {
            for entry in entries.flatten() {
                let path = entry.path();
                if path.is_file() {
                    results.push(scan_single_file(&path, &ioc_map));
                }
            }
        }
    }

    results
}

fn scan_single_file(path: &Path, ioc_map: &HashMap<&str, &str>) -> ScanResult {
    let path_str = path.to_string_lossy().to_string();

    match hash_file_sha256(path) {
        Ok(hash) => {
            if let Some(label) = ioc_map.get(hash.as_str()) {
                ScanResult {
                    path: path_str,
                    sha256: Some(hash),
                    status: ScanStatus::Match(label.to_string()),
                }
            } else {
                ScanResult {
                    path: path_str,
                    sha256: Some(hash),
                    status: ScanStatus::Clean,
                }
            }
        }
        Err(e) => ScanResult {
            path: path_str,
            sha256: None,
            status: ScanStatus::Error(e.to_string()),
        },
    }
}

#[cfg(test)]
mod tests {
    use super::*;
    use crate::ioc::IocEntry;
    use std::io::Write;

    #[test]
    fn test_scan_clean_file() {
        let mut tmpfile = tempfile::NamedTempFile::new().unwrap();
        write!(tmpfile, "clean content").unwrap();
        let iocs = vec![IocEntry {
            hash: "aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa".to_string(),
            label: "malware".to_string(),
        }];
        let results = scan_target(tmpfile.path(), &iocs);
        assert_eq!(results.len(), 1);
        assert_eq!(results[0].status, ScanStatus::Clean);
    }

    #[test]
    fn test_scan_matching_file() {
        let mut tmpfile = tempfile::NamedTempFile::new().unwrap();
        write!(tmpfile, "Hello, world!").unwrap();
        let hash = hash_file_sha256(tmpfile.path()).unwrap();
        let iocs = vec![IocEntry {
            hash: hash.clone(),
            label: "test malware".to_string(),
        }];
        let results = scan_target(tmpfile.path(), &iocs);
        assert_eq!(results.len(), 1);
        assert_eq!(
            results[0].status,
            ScanStatus::Match("test malware".to_string())
        );
    }
}
