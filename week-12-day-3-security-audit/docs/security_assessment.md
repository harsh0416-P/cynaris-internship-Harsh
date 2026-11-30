# Security Assessment — Indian Business Data Platform

## 1. Executive Summary

A local security audit was performed on the Indian Business Data Platform developed during Week 12, Day 1.

The audit examined dataset integrity, potential personally identifiable information (PII), possible hardcoded credentials, environment-file exposure, and output-directory accessibility.

**Audit result:**
- Dataset records: 600
- Dataset columns: 15
- Total findings: 1
- Medium-severity findings: 1
- High-severity findings: 0
- Critical-severity findings: 0

The audit identified an environment-file protection issue. The repository-level `.env` file was not initially excluded by Git.

## 2. Audit Objectives

The objectives were to:

1. Identify potential sensitive or personal-data columns.
2. Detect possible hardcoded credentials in selected source and configuration files.
3. Check for environment-file exposure risks.
4. Validate basic dataset integrity.
5. Verify output-directory accessibility.
6. Recommend practical security improvements.

## 3. Audit Scope

| Component | Audit activity |
|---|---|
| Dataset | File existence, readability, missing values, duplicates |
| Dataset schema | Potential PII column-name detection |
| Source code | Possible hardcoded credentials and private-key markers |
| Configuration | Credential-pattern inspection |
| Environment files | Presence check without reading contents |
| Output directory | Directory creation and accessibility |

The audit uses the dataset from `week-12-day-1-production-architecture/data/indian_business_data.csv`.

## 4. Findings

### Finding 1: Environment File Not Excluded by Git

- **Category:** Environment file exposure
- **Severity:** Medium
- **Affected file:** Repository root `.env`
- **Status:** Remediated

**Observation:**

The audit detected that a `.env` file existed in the repository root. Its contents were deliberately not inspected.

Initially, `git check-ignore -v .env` returned no matching rule, indicating that Git was not ignoring the file.

**Risk:**

If accidentally committed or pushed, environment files may expose API keys, passwords, tokens, or other sensitive configuration values.

**Remediation performed:**

Added the following rules to the repository-level `.gitignore`:

```gitignore
# Sensitive environment files
.env
.env.*
!.env.example
```

Verified the fix using:

```powershell
git check-ignore -v .env
```

Git confirmed that `.env` is now ignored.

**Recommendation:**

- Never commit actual environment files.
- Store credentials in environment variables or a secrets manager.
- Rotate credentials immediately if exposure is suspected.
- Use `.env.example` only for non-sensitive configuration templates.

## 5. Dataset Integrity Assessment

The audit successfully loaded the Indian Business Dataset.

| Metric | Result |
|---|---:|
| Rows | 600 |
| Columns | 15 |
| File size | 55,689 bytes |
| Dataset readable | Yes |

No potential PII column names were detected by the configured checks.

Missing-value and duplicate-record checks were included in the audit implementation. Any detected issues are classified as data-quality findings rather than security vulnerabilities.

## 6. Source-Code Security Assessment

The audit inspected selected Python and configuration files for:

- Possible hardcoded API keys.
- Password and secret assignments.
- Token-like values.
- Private-key markers.

Credential values are never printed in the report.

Pattern-based detection may produce false positives and does not guarantee that all credentials have been identified.

## 7. Security Recommendations

1. Keep `.env` and other secret-bearing files outside version control.
2. Use environment variables or a secrets manager for credentials.
3. Apply least-privilege access to datasets and application resources.
4. Avoid exposing sensitive values in logs and reports.
5. Validate input data before processing.
6. Maintain regular backups and integrity checks.
7. Review repository changes before committing and pushing.
8. Conduct periodic security audits and dependency reviews.

## 8. Limitations

This assessment is a local static security audit.

It does not include:

- Network penetration testing.
- Live application authentication testing.
- Infrastructure or cloud-permission testing.
- Encryption-at-rest verification.
- Full dependency vulnerability scanning.
- Comprehensive PII detection inside every dataset value.

The results should not be interpreted as proof that the platform is completely secure.

## 9. Deliverables

The following artifacts were generated:

- `src/security_audit.py` — security audit implementation.
- `outputs/security_audit_report.json` — structured audit report.
- `outputs/security_findings.csv` — findings in tabular format.
- `docs/security_assessment.md` — security assessment documentation.

## 10. Conclusion

The audit successfully examined the selected components of the Indian Business Data Platform and identified one medium-severity environment-file exposure risk.

The issue was addressed by adding repository-level Git ignore rules and verifying that the `.env` file is now ignored.

The audit provides a repeatable baseline for identifying selected security and data-quality risks. Further security testing is recommended before deploying the platform in a production environment.