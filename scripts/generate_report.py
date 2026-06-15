from fpdf import FPDF
import datetime

class ReportPDF(FPDF):
    def header(self):
        if self.page_no() > 1:
            self.set_font("Helvetica", "I", 8)
            self.cell(0, 8, "TP2 - File Integrity Checker and IOC Matcher", align="C")
            self.ln(10)

    def footer(self):
        if self.page_no() > 1:
            self.set_y(-15)
            self.set_font("Helvetica", "I", 8)
            self.cell(0, 10, f"Page {self.page_no() - 1}", align="C")

    def chapter_title(self, title):
        self.set_font("Helvetica", "B", 14)
        self.set_fill_color(230, 230, 230)
        self.cell(0, 10, title, new_x="LMARGIN", new_y="NEXT", fill=True)
        self.ln(4)

    def chapter_body(self, text):
        self.set_font("Helvetica", "", 11)
        self.multi_cell(0, 6, text)
        self.ln(2)

    def bullet(self, text, indent=10):
        self.set_font("Helvetica", "", 11)
        self.set_x(self.l_margin + indent)
        self.multi_cell(0, 6, f" - {text}")

    def code_block(self, text):
        self.set_font("Courier", "", 9)
        self.set_fill_color(240, 240, 240)
        self.set_draw_color(200, 200, 200)
        self.multi_cell(0, 5, text, fill=True)
        self.set_draw_color(0, 0, 0)
        self.ln(2)

    def screenshot_placeholder(self, caption):
        self.set_font("Helvetica", "I", 10)
        self.set_draw_color(150, 150, 150)
        self.set_fill_color(245, 245, 245)
        y_before = self.get_y()
        self.rect(20, y_before, 170, 50)
        self.set_xy(20, y_before + 20)
        self.cell(170, 10, f"[ Screenshot: {caption} ]", align="C")
        self.set_y(y_before + 55)
        self.set_font("Helvetica", "B", 10)
        self.cell(0, 6, caption, align="C")
        self.ln(8)
        self.set_fill_color(0, 0, 0)
        self.set_draw_color(0, 0, 0)


def build_report():
    pdf = ReportPDF("P", "mm", "A4")
    pdf.set_auto_page_break(auto=True, margin=20)

    # ---------- TITLE PAGE ----------
    pdf.add_page()
    pdf.ln(40)
    pdf.set_font("Helvetica", "B", 24)
    pdf.cell(0, 15, "TP2 - File Integrity Checker", align="C", new_x="LMARGIN", new_y="NEXT")
    pdf.cell(0, 15, "and IOC Matcher in Rust", align="C", new_x="LMARGIN", new_y="NEXT")
    pdf.ln(10)
    pdf.set_font("Helvetica", "", 14)
    pdf.cell(0, 8, "Module 7.1 - Programming with Rust", align="C", new_x="LMARGIN", new_y="NEXT")
    pdf.ln(20)
    pdf.set_font("Helvetica", "", 12)
    pdf.cell(0, 8, "Student: [First Name Last Name]", align="C", new_x="LMARGIN", new_y="NEXT")
    pdf.cell(0, 8, "GitHub: [https://github.com/username/tp2_integrity_checker]", align="C", new_x="LMARGIN", new_y="NEXT")
    pdf.cell(0, 8, f"Date: {datetime.date.today().strftime('%B %d, %Y')}", align="C", new_x="LMARGIN", new_y="NEXT")
    pdf.ln(30)
    pdf.set_font("Helvetica", "I", 10)
    pdf.cell(0, 8, "Teacher: S. Biha", align="C", new_x="LMARGIN", new_y="NEXT")
    pdf.cell(0, 8, "Academic year 2025-2026", align="C", new_x="LMARGIN", new_y="NEXT")

    # ---------- 1. OBJECTIVE ----------
    pdf.add_page()
    pdf.chapter_title("1. Objective")
    pdf.chapter_body(
        "The goal of this lab work is to build a command-line tool written in Rust that scans "
        "a file or a directory, calculates the SHA-256 hash of each file, compares the result "
        "with a local list of Indicators of Compromise (IOCs), and generates a CSV report."
    )
    pdf.chapter_body(
        "File integrity checking is a fundamental defensive security technique. By computing "
        "cryptographic hashes of files and comparing them against known-bad hashes (IOCs), "
        "an analyst can quickly detect the presence of suspicious or malicious files on a system."
    )
    pdf.chapter_body(
        "An Indicator of Compromise (IOC) is a piece of forensic data -- such as a file hash, "
        "IP address, or domain name -- that identifies potentially malicious activity on a "
        "network or endpoint. In this tool, IOCs are SHA-256 hashes associated with a descriptive label."
    )

    # ---------- 2. ENVIRONMENT ----------
    pdf.chapter_title("2. Environment")
    pdf.chapter_body("The tool was developed and executed inside a Docker Compose environment.")

    pdf.set_font("Helvetica", "B", 11)
    pdf.cell(0, 7, "Docker Compose setup:", new_x="LMARGIN", new_y="NEXT")
    pdf.code_block(
        "docker compose up -d --build\n"
        "docker exec -it rust-labs bash\n"
        "cd /workspace/tp2_integrity_checker"
    )

    pdf.set_font("Helvetica", "B", 11)
    pdf.cell(0, 7, "Rust toolchain:", new_x="LMARGIN", new_y="NEXT")
    pdf.code_block(
        "rustc 1.96.0 (ac68faa20 2026-05-25)\n"
        "cargo 1.96.0\n"
        "cargo fmt 1.96.0\n"
        "cargo clippy 1.96.0"
    )

    pdf.screenshot_placeholder("01_environment - Docker container and Rust toolchain")

    # ---------- 3. IMPLEMENTATION ----------
    pdf.chapter_title("3. Implementation")
    pdf.chapter_body(
        "The project is split into five source files, each responsible for a distinct concern:"
    )

    pdf.set_font("Helvetica", "B", 11)
    pdf.cell(0, 7, "3.1 Hashing module (src/hashing.rs)", new_x="LMARGIN", new_y="NEXT")
    pdf.chapter_body(
        "The hash_file_sha256() function opens a file, reads it in 8 KB chunks, and feeds each "
        "chunk into a SHA-256 hasher from the sha2 crate. The resulting 32-byte digest is "
        "formatted as a lowercase hexadecimal string. Chunked reading allows hashing files of "
        "arbitrary size without loading the entire file into memory."
    )

    pdf.set_font("Helvetica", "B", 11)
    pdf.cell(0, 7, "3.2 IOC parsing module (src/ioc.rs)", new_x="LMARGIN", new_y="NEXT")
    pdf.chapter_body(
        "The load_iocs() function reads the IOC file line by line. Empty lines and lines "
        "starting with '#' (comments) are skipped. Each remaining line is split on the first "
        "comma into a hash and a label. The hash is validated using is_valid_sha256(), which "
        "checks that it is exactly 64 hexadecimal characters. Invalid lines are counted but "
        "do not stop execution. Valid entries are stored in a Vec<IocEntry>."
    )

    pdf.set_font("Helvetica", "B", 11)
    pdf.cell(0, 7, "3.3 Scanner module (src/scanner.rs)", new_x="LMARGIN", new_y="NEXT")
    pdf.chapter_body(
        "The scan_target() function accepts a path and an IOC list. If the path is a file, it "
        "scans that single file. If it is a directory, it iterates over all regular files. "
        "Each file is hashed and compared against the IOC entries using a HashMap for O(1) "
        "lookup. Results are stored as ScanResult structs with path, SHA-256, and status "
        "(Clean, Match, or Error)."
    )

    pdf.set_font("Helvetica", "B", 11)
    pdf.cell(0, 7, "3.4 Report module (src/report.rs)", new_x="LMARGIN", new_y="NEXT")
    pdf.chapter_body(
        "The generate_csv_report() function writes a CSV file with columns: path, sha256, "
        "status, label. The print_summary() function prints a formatted summary to the terminal "
        "showing the number of files scanned, IOC entries loaded, invalid lines, matches found, "
        "and errors encountered. Any matches are listed individually."
    )

    pdf.set_font("Helvetica", "B", 11)
    pdf.cell(0, 7, "3.5 Command-line handling (src/main.rs)", new_x="LMARGIN", new_y="NEXT")
    pdf.chapter_body(
        "The main() function parses --target, --ioc, and --report arguments manually. If any "
        "are missing, it prints a usage message and exits. Errors such as missing files or "
        "IOC parse failures produce clear error messages. The main execution path avoids "
        "uncontrolled unwrap() or expect() calls."
    )

    # ---------- 4. EXECUTION EVIDENCE ----------
    pdf.chapter_title("4. Execution Evidence")

    pdf.chapter_body("The following screenshots document the successful execution of the tool.")

    pdf.screenshot_placeholder("02_sha256sum - Verifying file hashes with Linux sha256sum")
    pdf.screenshot_placeholder("03_cargo_run - Program output scanning sample files")

    pdf.set_font("Helvetica", "B", 11)
    pdf.cell(0, 7, "Generated CSV report:", new_x="LMARGIN", new_y="NEXT")
    pdf.code_block(
        "path,sha256,status,label\n"
        "samples/files/notes.txt,1888673...,CLEAN,\n"
        "samples/files/suspicious_dropper.txt,44ea92...,MATCH,Demo suspicious test sample\n"
        "samples/files/clean_readme.txt,70bbea...,CLEAN,"
    )
    pdf.ln(2)

    pdf.screenshot_placeholder("04_cargo_test - Unit test results (6/6 pass)")
    pdf.screenshot_placeholder("05_cargo_clippy - Lint checks pass with -D warnings")

    # ---------- 5. DISCUSSION ----------
    pdf.chapter_title("5. Discussion")

    pdf.set_font("Helvetica", "B", 11)
    pdf.cell(0, 7, "Invalid IOC handling:", new_x="LMARGIN", new_y="NEXT")
    pdf.chapter_body(
        "The IOC parser gracefully ignores empty lines, comment lines, and malformed lines "
        "(e.g., hashes that are not 64 hexadecimal characters). Invalid lines are counted and "
        "reported in the summary but do not interrupt the scan. This ensures that a single "
        "typo in the IOC file does not prevent the entire analysis from running."
    )

    pdf.set_font("Helvetica", "B", 11)
    pdf.cell(0, 7, "Missing-file handling:", new_x="LMARGIN", new_y="NEXT")
    pdf.chapter_body(
        "If the target path or IOC file does not exist, the program prints a clear error "
        "message and exits with a non-zero status code. If an individual file cannot be read "
        "(e.g., permission denied), the scanner records an error for that file and continues "
        "with the remaining files. The program never panics or crashes due to I/O errors."
    )

    pdf.set_font("Helvetica", "B", 11)
    pdf.cell(0, 7, "Why SHA-256 over MD5 or SHA-1:", new_x="LMARGIN", new_y="NEXT")
    pdf.chapter_body(
        "SHA-256 is preferred over MD5 (128-bit) and SHA-1 (160-bit) because both MD5 and "
        "SHA-1 are cryptographically broken. MD5 is vulnerable to collision attacks, and "
        "SHA-1 has demonstrated practical collision attacks (SHAttered). SHA-256, part of "
        "the SHA-2 family, produces a 256-bit digest and is currently considered secure for "
        "file integrity verification. It also provides a sufficiently large space to avoid "
        "accidental hash collisions in realistic file sets."
    )

    pdf.set_font("Helvetica", "B", 11)
    pdf.cell(0, 7, "Possible improvements:", new_x="LMARGIN", new_y="NEXT")
    pdf.bullet("Recursive directory scanning (walk subdirectories)")
    pdf.bullet("JSON output format (--json flag)")
    pdf.bullet("--only-matches flag to show only suspicious files")
    pdf.bullet("Known-good manifest mode (allowlist)")
    pdf.bullet("Parallel scanning using Rust threads")
    pdf.bullet("Integration tests using the samples/ directory")
    pdf.bullet("Cargo audit integration for dependency vulnerability scanning")

    # ---------- 6. CONCLUSION ----------
    pdf.chapter_title("6. Conclusion")
    pdf.chapter_body(
        "This lab provided practical experience in systems programming with Rust applied to "
        "a defensive security workflow. The key concepts practiced include: safe file I/O, "
        "cryptographic hashing with the sha2 crate, structured argument parsing, "
        "error handling with Result and Option, directory traversal, and CSV report generation."
    )
    pdf.chapter_body(
        "The resulting tool reliably scans files, detects known IOCs, and produces reproducible "
        "evidence in both terminal and CSV formats. All code compiles without warnings, passes "
        "cargo clippy with -D warnings, and includes six unit tests covering the core functions."
    )

    pdf.chapter_body(
        "The project is available at: https://github.com/[username]/tp2_integrity_checker"
    )

    pdf.output("/workspace/tp2_integrity_checker/report/TP2_Rust_Integrity_Checker_FirstName_LastName.pdf")
    print("PDF report generated successfully.")


if __name__ == "__main__":
    build_report()
