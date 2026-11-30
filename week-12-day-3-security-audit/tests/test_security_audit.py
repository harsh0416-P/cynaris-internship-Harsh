
import sys
import unittest
from pathlib import Path
from unittest.mock import patch, MagicMock

# Add src directory to Python path
PROJECT_DIR = Path(__file__).resolve().parents[1]
SRC_DIR = PROJECT_DIR / "src"

sys.path.insert(0, str(SRC_DIR))

import security_audit


class TestSecurityAudit(unittest.TestCase):

    def setUp(self):
        security_audit.findings.clear()

    def test_add_finding(self):
        security_audit.add_finding(
            "test_category",
            "LOW",
            "test_file.py",
            "Test description",
            "Test recommendation",
        )

        self.assertEqual(len(security_audit.findings), 1)
        self.assertEqual(
            security_audit.findings[0]["severity"],
            "LOW",
        )

    def test_environment_file_ignored(self):
        mock_result = MagicMock()
        mock_result.returncode = 0

        with (
            patch.object(
                security_audit.Path,
                "exists",
                return_value=True,
            ),
            patch(
                "security_audit.subprocess.run",
                return_value=mock_result,
            ),
        ):
            security_audit.audit_environment_files()

        self.assertEqual(len(security_audit.findings), 0)

    def test_environment_file_not_ignored(self):
        mock_result = MagicMock()
        mock_result.returncode = 1

        with (
            patch.object(
                security_audit.Path,
                "exists",
                return_value=True,
            ),
            patch(
                "security_audit.subprocess.run",
                return_value=mock_result,
            ),
        ):
            security_audit.audit_environment_files()

        self.assertEqual(len(security_audit.findings), 1)
        self.assertEqual(
            security_audit.findings[0]["severity"],
            "HIGH",
        )

    def test_placeholder_secret_detection(self):
        self.assertIn(
            "your_api_key",
            security_audit.PLACEHOLDERS,
        )

    def test_private_key_pattern_detection(self):
        sample = "-----BEGIN RSA PRIVATE KEY-----"

        self.assertIsNotNone(
            security_audit.PRIVATE_KEY_PATTERN.search(sample)
        )

    def test_pii_column_detection(self):
        column = "customer_email"

        detected = any(
            security_audit.re.search(
                pattern,
                column,
                security_audit.re.IGNORECASE,
            )
            for pattern in security_audit.PII_COLUMN_PATTERNS
        )

        self.assertTrue(detected)


if __name__ == "__main__":
    unittest.main(verbosity=2)
