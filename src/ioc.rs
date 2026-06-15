use std::fs::File;
use std::io::{BufRead, BufReader};
use std::path::Path;

#[derive(Debug, Clone, PartialEq, Eq)]
pub struct IocEntry {
    pub hash: String,
    pub label: String,
}

pub fn is_valid_sha256(value: &str) -> bool {
    if value.len() != 64 {
        return false;
    }
    value.chars().all(|c| c.is_ascii_hexdigit())
}

pub fn load_iocs(path: &Path) -> Result<(Vec<IocEntry>, usize), std::io::Error> {
    let file = File::open(path)?;
    let reader = BufReader::new(file);
    let mut entries = Vec::new();
    let mut invalid_count = 0usize;

    for line in reader.lines() {
        let line = line?;
        let trimmed = line.trim();

        if trimmed.is_empty() || trimmed.starts_with('#') {
            continue;
        }

        let parts: Vec<&str> = trimmed.splitn(2, ',').collect();
        if parts.len() < 2 {
            invalid_count += 1;
            continue;
        }

        let hash = parts[0].trim();
        let label = parts[1].trim().to_string();

        if !is_valid_sha256(hash) {
            invalid_count += 1;
            continue;
        }

        entries.push(IocEntry {
            hash: hash.to_lowercase(),
            label,
        });
    }

    Ok((entries, invalid_count))
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn test_valid_sha256() {
        assert!(is_valid_sha256(
            "44ea92bec1f9e8aa690d8aceddf1294e9fb4a71d39769d6f383e3915ac76bb3b"
        ));
        assert!(is_valid_sha256(
            "aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa"
        ));
    }

    #[test]
    fn test_invalid_sha256() {
        assert!(!is_valid_sha256("not-a-hex-string"));
        assert!(!is_valid_sha256(""));
        assert!(!is_valid_sha256(
            "44ea92bec1f9e8aa690d8aceddf1294e9fb4a71d39769d6f383e3915ac76bb3Z"
        ));
        assert!(!is_valid_sha256(
            "44ea92bec1f9e8aa690d8aceddf1294e9fb4a71d39769d6f383e3915ac76bb3"
        ));
    }
}
