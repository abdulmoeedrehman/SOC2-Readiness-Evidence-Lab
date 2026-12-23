"""Behavioral checks: detection, input failures, time boundaries and traceability."""
import csv
import shutil
import tempfile
import unittest
from datetime import timedelta
from pathlib import Path

from soc2_lab import AS_OF, assess, generate


class EvidenceChecks(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.root = Path(self.temp.name)
        for source in Path(__file__).parent.glob("*.csv"):
            shutil.copyfile(source, self.root / source.name)

    def tearDown(self):
        self.temp.cleanup()

    def edit(self, name, change):
        path = self.root / name
        with path.open(encoding="utf-8", newline="") as stream:
            reader = csv.DictReader(stream)
            fields, rows = reader.fieldnames, list(reader)
        change(rows)
        with path.open("w", encoding="utf-8", newline="") as stream:
            writer = csv.DictWriter(stream, fieldnames=fields)
            writer.writeheader()
            writer.writerows(rows)

    def test_baseline_exceptions_are_traceable_and_aggregated(self):
        result = generate(self.root)
        self.assertEqual((result["observations"], result["failed_observations"], result["findings"]), (22, 6, 8))
        failed = {(r["control_id"], r["item_id"]) for r in assess(self.root) if r["result"] == "FAIL"}
        self.assertEqual(failed, {("CTL-01", "U003"), ("CTL-02", "U007"), ("CTL-03", "U005"), ("CTL-04", "CH003"), ("CTL-04", "CH005"), ("CTL-05", "V002")})
        for row in assess(self.root):
            with (self.root / row["evidence_file"]).open(encoding="utf-8", newline="") as stream:
                source = list(csv.reader(stream))
            self.assertEqual(source[row["csv_row"]-1][0], row["item_id"])

    def test_missing_or_empty_evidence_cannot_pass(self):
        path = self.root / "evidence_logging.csv"
        path.unlink()
        with self.assertRaises(FileNotFoundError):
            assess(self.root)
        path.write_text("system_id,enabled,retention_days,last_alert_test,alert_received\n", encoding="utf-8")
        with self.assertRaisesRegex(ValueError, "empty population"):
            assess(self.root)

    def test_invalid_boolean_or_duplicate_id_is_rejected(self):
        self.edit("evidence_users.csv", lambda rows: rows[0].update(mfa="unknown"))
        with self.assertRaises(ValueError):
            assess(self.root)
        self.edit("evidence_users.csv", lambda rows: rows[0].update(mfa="true"))
        self.edit("evidence_users.csv", lambda rows: rows.append(rows[0].copy()))
        with self.assertRaisesRegex(ValueError, "duplicate"):
            assess(self.root)

    def test_unknown_review_account_and_future_date_are_rejected(self):
        self.edit("evidence_access_reviews.csv", lambda rows: rows[0].update(user_id="UNKNOWN"))
        with self.assertRaisesRegex(ValueError, "unknown"):
            assess(self.root)
        self.edit("evidence_access_reviews.csv", lambda rows: rows[0].update(user_id="U001", reviewed_at="2027-01-01T00:00:00Z"))
        with self.assertRaisesRegex(ValueError, "after"):
            assess(self.root)

    def test_exact_24_hour_offboarding_boundary(self):
        self.edit("evidence_users.csv", lambda rows: rows[7].update(disabled_at="2026-11-11T12:00:00Z"))
        rows = assess(self.root)
        self.assertEqual(next(r["result"] for r in rows if r["item_id"] == "U008"), "PASS")
        self.edit("evidence_users.csv", lambda rows: rows[7].update(disabled_at="2026-11-11T12:00:01Z"))
        self.assertEqual(next(r["result"] for r in assess(self.root) if r["item_id"] == "U008"), "FAIL")

    def test_exact_review_age_boundary(self):
        boundary = AS_OF - timedelta(days=90)
        self.edit("evidence_access_reviews.csv", lambda rows: rows[2].update(reviewed_at=boundary.isoformat()))
        self.assertEqual(next(r["result"] for r in assess(self.root) if r["control_id"] == "CTL-03" and r["item_id"] == "U005"), "PASS")
        self.edit("evidence_access_reviews.csv", lambda rows: rows[2].update(reviewed_at=(boundary-timedelta(seconds=1)).isoformat()))
        self.assertEqual(next(r["result"] for r in assess(self.root) if r["control_id"] == "CTL-03" and r["item_id"] == "U005"), "FAIL")

    def test_service_account_is_excluded_from_human_rules(self):
        self.assertFalse(any(r["item_id"] == "S001" for r in assess(self.root)))

    def test_source_correction_changes_only_relevant_observation(self):
        before = {(r["control_id"], r["item_id"]): r["result"] for r in assess(self.root)}
        self.edit("evidence_users.csv", lambda rows: rows[2].update(mfa="true"))
        after = {(r["control_id"], r["item_id"]): r["result"] for r in assess(self.root)}
        self.assertEqual([key for key in before if before[key] != after[key]], [("CTL-01", "U003")])

    def test_no_eligible_population_cannot_pass(self):
        self.edit("evidence_vulnerabilities.csv", lambda rows: [r.update(severity="low") for r in rows])
        with self.assertRaisesRegex(ValueError, "zero eligible"):
            assess(self.root)

    def test_validation_failure_preserves_previous_reports(self):
        generate(self.root)
        previous = (self.root / "ASSESSMENT_REPORT.md").read_bytes()
        self.edit("evidence_logging.csv", lambda rows: rows[0].update(enabled="invalid"))
        with self.assertRaises(ValueError):
            generate(self.root)
        self.assertEqual(previous, (self.root / "ASSESSMENT_REPORT.md").read_bytes())


if __name__ == "__main__":
    unittest.main()
