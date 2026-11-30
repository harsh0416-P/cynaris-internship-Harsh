
from __future__ import annotations

import json
import re
import subprocess
from datetime import datetime, timezone
from pathlib import Path

import pandas as pd


# --------------------------------------------------
# 1. Project paths
# --------------------------------------------------

PROJECT_ROOT = Path(__file__).resolve().parents[2]
DAY1_DIR = PROJECT_ROOT / "week-12-day-1-production-architecture"
DAY3_DIR = Path(__file__).resolve().parents[1]

DATASET_PATH = DAY1_DIR / "data" / "indian_business_data.csv"
OUTPUT_DIR = DAY3_DIR / "outputs"

# Never read or print environment-file contents.
SENSITIVE_FILES = [PROJECT_ROOT / ".env"]

findings = []


# --------------------------------------------------
# 2. Security patterns
# --------------------------------------------------

PII_COLUMN_PATTERNS = [
    r"email",
    r"phone",
    r"mobile",
    r"aadhaar",
    r"pan",
    r"passport",
    r"ssn",
    r"full[_ ]?name",
    r"date[_ ]?of[_ ]?birth",
]

SECRET_ASSIGNMENT_PATTERN = re.compile(
    r"""(?i)\b(api[_-]?key|secret|password|token|access[_-]?key)\b"""
    r"""\s*[:=]\s*["']([^"']{8,})["']"""
)

PRIVATE_KEY_PATTERN = re.compile(
    r"-----BEGIN [A-Z ]*PRIVATE KEY-----"
)

PLACEHOLDERS = {
    "your_api_key",
    "your_secret",
    "your_password",
    "changeme",
    "change_me",
    "example",
    "dummy",
    "placeholder",
    "xxxxxxxx",
}


# --------------------------------------------------
# 3. Finding helper
# --------------------------------------------------

def add_finding(category, severity, file, description, recommendation):
    findings.append({
        "category": category,
        "severity": severity,
        "file": str(file),
        "description": description,
        "recommendation": recommendation,
    })


# --------------------------------------------------
# 4. Dataset security and data-quality audit
# --------------------------------------------------

def audit_dataset():
    if not DATASET_PATH.exists():
        add_finding(
            "file_integrity",
            "HIGH",
            DATASET_PATH,
            "Expected dataset file was not found.",
            "Verify the dataset location and restore the expected file.",
        )
        return

    if not DATASET_PATH.is_file():
        add_finding(
            "file_integrity",
            "HIGH",
            DATASET_PATH,
            "Dataset path is not a regular file.",
            "Check the dataset path and file type.",
        )
        return

    if DATASET_PATH.stat().st_size == 0:
        add_finding(
            "file_integrity",
            "HIGH",
            DATASET_PATH,
            "Dataset file is empty.",
            "Restore or regenerate the dataset.",
        )
        return

    try:
        df = pd.read_csv(DATASET_PATH)
    except Exception:
        add_finding(
            "file_integrity",
            "HIGH",
            DATASET_PATH,
            "Dataset could not be read.",
            "Validate the CSV format and file integrity.",
        )
        return

    # Potential PII column names
    for column in df.columns:
        if any(
            re.search(pattern, str(column), re.IGNORECASE)
            for pattern in PII_COLUMN_PATTERNS
        ):
            add_finding(
                "potential_pii",
                "HIGH",
                DATASET_PATH,
                f"Potential personal-data column detected: {column}",
                "Review whether the column is necessary and apply "
                "masking or access restrictions where appropriate.",
            )

    # Missing values
    missing_count = int(df.isna().sum().sum())

    if missing_count:
        add_finding(
            "data_quality",
            "LOW",
            DATASET_PATH,
            f"Dataset contains {missing_count} missing values.",
            "Review missing values and document the handling strategy.",
        )

    # Duplicate rows
    duplicate_count = int(df.duplicated().sum())

    if duplicate_count:
        add_finding(
            "data_quality",
            "LOW",
            DATASET_PATH,
            f"Dataset contains {duplicate_count} duplicate rows.",
            "Investigate duplicate records before downstream analysis.",
        )

    print(f"Dataset rows: {len(df)}")
    print(f"Dataset columns: {len(df.columns)}")
    print(f"Dataset size: {DATASET_PATH.stat().st_size} bytes")


# --------------------------------------------------
# 5. Source-code credential audit
# --------------------------------------------------

def audit_source_files():
    allowed_extensions = {
        ".py",
        ".json",
        ".yaml",
        ".yml",
        ".toml",
        ".ini",
        ".cfg",
    }

    excluded_directories = {
        ".venv",
        "venv",
        "__pycache__",
        ".git",
        "node_modules",
    }

    scan_directories = [
        DAY1_DIR / "src",
        DAY1_DIR / "config",
    ]

    for directory in scan_directories:
        if not directory.exists():
            continue

        for file_path in directory.rglob("*"):
            if not file_path.is_file():
                continue

            if any(
                part in excluded_directories
                for part in file_path.parts
            ):
                continue

            if file_path.suffix.lower() not in allowed_extensions:
                continue

            try:
                content = file_path.read_text(
                    encoding="utf-8",
                    errors="ignore",
                )
            except OSError:
                add_finding(
                    "source_access",
                    "MEDIUM",
                    file_path,
                    "Source file could not be inspected.",
                    "Check file access and permissions.",
                )
                continue

            # Private-key detection
            if PRIVATE_KEY_PATTERN.search(content):
                add_finding(
                    "exposed_private_key",
                    "CRITICAL",
                    file_path,
                    "Private-key marker detected in a source file.",
                    "Remove the key, rotate it immediately, and use "
                    "a secure secrets manager.",
                )

            # Possible hardcoded credentials
            for match in SECRET_ASSIGNMENT_PATTERN.finditer(content):
                secret_value = match.group(2).strip()
                normalized = secret_value.lower()

                if normalized in PLACEHOLDERS:
                    continue

                if normalized.startswith(("<", "${")):
                    continue

                add_finding(
                    "possible_hardcoded_secret",
                    "HIGH",
                    file_path,
                    f"Possible hardcoded {match.group(1)} detected. "
                    "Value intentionally withheld.",
                    "Move credentials to environment variables or "
                    "a secrets manager. Rotate exposed credentials.",
                )


# --------------------------------------------------
# 6. Environment-file Git protection audit
# --------------------------------------------------

def audit_environment_files():
    for file_path in SENSITIVE_FILES:
        if not file_path.exists():
            continue

        try:
            relative_path = file_path.relative_to(PROJECT_ROOT)

            result = subprocess.run(
                [
                    "git",
                    "check-ignore",
                    "--quiet",
                    str(relative_path),
                ],
                cwd=PROJECT_ROOT,
                capture_output=True,
                check=False,
                text=True,
            )

            if result.returncode == 0:
                print(
                    f"Environment file is Git-ignored: "
                    f"{relative_path}"
                )

            elif result.returncode == 1:
                add_finding(
                    "environment_file",
                    "HIGH",
                    file_path,
                    "Environment file exists but is not ignored by Git.",
                    "Add the file to the repository-level .gitignore "
                    "and verify using git check-ignore.",
                )

            else:
                add_finding(
                    "environment_file_check",
                    "MEDIUM",
                    file_path,
                    "Git could not verify environment-file ignore status.",
                    "Check Git availability and repository configuration.",
                )

        except (OSError, ValueError):
            add_finding(
                "environment_file_check",
                "MEDIUM",
                file_path,
                "Could not verify environment-file Git protection.",
                "Verify Git availability and repository configuration.",
            )


# --------------------------------------------------
# 7. Output-directory accessibility audit
# --------------------------------------------------

def audit_output_directory():
    try:
        OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

        if not OUTPUT_DIR.is_dir():
            raise OSError("Output path is not a directory.")

    except OSError:
        add_finding(
            "output_access",
            "HIGH",
            OUTPUT_DIR,
            "Output directory is unavailable or cannot be created.",
            "Check directory permissions and available disk space.",
        )


# --------------------------------------------------
# 8. Report generation
# --------------------------------------------------

def generate_report():
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    report = {
        "audit_name": "Indian Business Data Platform Security Audit",
        "generated_at_utc": datetime.now(timezone.utc).isoformat(),
        "scope": [
            "Dataset structure and basic integrity",
            "Potential PII column names",
            "Credential patterns in selected source/config files",
            "Environment-file Git ignore protection",
            "Output-directory accessibility",
        ],
        "finding_count": len(findings),
        "findings": findings,
        "limitations": [
            "This is a static, local security audit.",
            "Credential pattern matching can produce false positives.",
            "Environment-file contents are never read.",
            "This audit does not replace penetration testing or "
            "a complete infrastructure security assessment.",
        ],
    }

    json_path = OUTPUT_DIR / "security_audit_report.json"
    csv_path = OUTPUT_DIR / "security_findings.csv"

    json_path.write_text(
        json.dumps(report, indent=4),
        encoding="utf-8",
    )

    pd.DataFrame(
        findings,
        columns=[
            "category",
            "severity",
            "file",
            "description",
            "recommendation",
        ],
    ).to_csv(csv_path, index=False)

    print("\nSECURITY AUDIT COMPLETED")
    print("-----------------------")
    print(f"Total findings: {len(findings)}")

    if findings:
        summary = pd.Series(
            [item["severity"] for item in findings]
        ).value_counts()

        print("\nFindings by severity:")
        print(summary.to_string())
    else:
        print("No findings detected by the configured checks.")

    print(f"\nJSON report: {json_path}")
    print(f"CSV report:  {csv_path}")


# --------------------------------------------------
# 9. Main
# --------------------------------------------------

def main():
    findings.clear()

    print("Starting security audit...")

    audit_dataset()
    audit_source_files()
    audit_environment_files()
    audit_output_directory()
    generate_report()


if __name__ == "__main__":
    main()
