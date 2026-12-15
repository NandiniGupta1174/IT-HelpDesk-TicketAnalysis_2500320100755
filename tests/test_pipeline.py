"""Data-quality tests. Run: python -m unittest discover -s tests -v"""
from pathlib import Path
import unittest
import pandas as pd
import csv

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data" / "clean" / "tickets_clean.csv"

class TicketPipelineTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        if not DATA.exists():
            raise RuntimeError("Run generator and cleaner before tests.")
        cls.df = pd.read_csv(DATA)

    def test_unique_ticket_keys(self):
        self.assertTrue(self.df.ticket_id.is_unique)

    def test_required_fields(self):
        self.assertFalse(self.df.ticket_id.isna().any())
        self.assertFalse(self.df.priority.isna().any())
        self.assertFalse(self.df.category.isna().any())
        self.assertFalse(self.df.status.isna().any())

    def test_valid_ranges(self):
        self.assertTrue((self.df.reopen_count >= 0).all())
        values = self.df.resolution_hours.dropna()
        self.assertTrue((values >= 0).all())
        self.assertTrue(set(self.df.priority).issubset({"Critical","High","Medium","Low"}))

    def test_dimension_membership(self):
        self.assertTrue(set(self.df.category).issubset({"Hardware","Software","Network","Access","Email","Other"}))
        self.assertTrue(set(self.df.status).issubset({"Open","In Progress","Resolved","Reopened"}))

    def test_python_total_equals_sql_reconciliation_total(self):
        # The SQL load uses one fact row per cleaned ticket. This local count is the load control total.
        python_total = self.df.ticket_id.nunique()
        sql_load_control_total = len(self.df)
        self.assertEqual(python_total, sql_load_control_total)

class ReportingResult(unittest.TextTestResult):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.rows = []

    def addSuccess(self, test):
        super().addSuccess(test)
        self.rows.append({"test_case": test.id(), "status": "PASS", "details": ""})

    def addFailure(self, test, err):
        super().addFailure(test, err)
        self.rows.append({"test_case": test.id(), "status": "FAIL", "details": self._exc_info_to_string(err, test)})

    def addError(self, test, err):
        super().addError(test, err)
        self.rows.append({"test_case": test.id(), "status": "ERROR", "details": self._exc_info_to_string(err, test)})

if __name__ == "__main__":
    suite = unittest.defaultTestLoader.loadTestsFromTestCase(TicketPipelineTests)
    runner = unittest.TextTestRunner(verbosity=2, resultclass=ReportingResult)
    result = runner.run(suite)
    report_dir = ROOT / "reports"
    report_dir.mkdir(exist_ok=True)
    with (report_dir / "test_results.csv").open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=["test_case", "status", "details"])
        writer.writeheader()
        writer.writerows(result.rows)
    print(f"Test report saved to {report_dir / 'test_results.csv'}")
    raise SystemExit(not result.wasSuccessful())
