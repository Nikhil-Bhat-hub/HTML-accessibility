import unittest
import csv
from pathlib import Path
from tempfile import TemporaryDirectory
from bs4 import BeautifulSoup
from scanner import scan_html
from scoring import calculate_score, overall_score
from report import save_csv_report


class AuditTests(unittest.TestCase):
    def test_weighted_score(self):
        page = scan_html('<html><body><img src="x"><a href=""></a></body></html>')
        self.assertEqual(calculate_score(page), 90)
        self.assertEqual(overall_score([page, scan_html('<title>OK</title>')]), 95)

    def test_decorative_rule(self):
        page = scan_html('<title>OK</title><img alt="" role="presentation"><img alt=""><img alt=" " role="none"><button><img alt="" aria-hidden="true"></button>')
        self.assertEqual([i["type"] for i in page["issues"]], ["Invalid empty alt"] * 3)
        self.assertEqual(calculate_score(page), 94)

    def test_paths_and_csv(self):
        html = '<html><head><title>OK</title></head><body><img alt="OK"><img><a href="x">Outer<a href="y">Inner</a></a></body></html>'
        page = scan_html(html)
        page["score"] = calculate_score(page)
        soup = BeautifulSoup(html, "html.parser")
        self.assertEqual([i["type"] for i in page["issues"]], ["Missing image alt", "Nested link"])
        for issue in page["issues"]:
            self.assertEqual(len(soup.select(issue["css_path"])), 1)
        with TemporaryDirectory() as directory:
            path = Path(directory) / "report.csv"
            save_csv_report([page], path)
            with path.open(encoding="utf-8-sig", newline="") as stream:
                rows = list(csv.DictReader(stream))
            self.assertEqual(rows[0]["CSS path"], page["issues"][0]["css_path"])
            self.assertEqual(rows[0]["Penalty points"], "2")

    def test_score_floor_and_scan_error(self):
        self.assertEqual(calculate_score(scan_html('<img>' * 60)), 0)
        self.assertEqual(overall_score([{"issues": [{"type": "Scan error"}]}]), 0)


if __name__ == "__main__":
    unittest.main()
