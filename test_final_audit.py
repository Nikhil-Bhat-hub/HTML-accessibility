import unittest
import json
from pathlib import Path
from tempfile import TemporaryDirectory
from scanner import scan_html
from auto_fix import preview_fixes
from folder_audit import audit_folder
from rules.contrast import rgb, contrast_ratio

class FinalAuditTests(unittest.TestCase):
    def test_rules(self):
        html = '<html><title>Demo</title><h1>A</h1><h3>B</h3><input><p style="color:#aaa;background:#fff">Text</p></html>'
        ids = {i["rule_id"] for i in scan_html(html)["issues"]}
        self.assertEqual(ids, {"HEAD001","FORM001","LAND001","LANG001","COLOR001"})

    def test_labels(self):
        html = '<html lang="en"><title>Demo</title><main><label for="a">Name</label><input id="a"><span id="b">Email</span><input aria-labelledby="b"></main></html>'
        self.assertFalse(scan_html(html)["issues"])

    def test_contrast(self):
        self.assertAlmostEqual(contrast_ratio(rgb("#000"),rgb("#fff")),21)
        self.assertAlmostEqual(contrast_ratio(rgb("#fff"),rgb("#fff")),1)

    def test_fixes_and_recursive_export(self):
        html = '<html><title>Demo</title><main><img role="presentation"></main></html>\n'
        result = preview_fixes(html,"en")
        self.assertEqual(len(result["changes"]),2)
        self.assertIn('alt=""',result["diff"])
        self.assertIn('lang="en"',result["diff"])
        self.assertFalse(scan_html(result["after"])["issues"])
        with TemporaryDirectory() as temp:
            root = Path(temp)/"input"
            (root/"nested").mkdir(parents=True)
            (root/"nested"/"demo.htm").write_text(html,encoding="utf-8")
            output = Path(temp)/"output"
            audit_folder(root,output,"en")
            data = json.loads((output/"audit.json").read_text())
            self.assertEqual(data["pages"][0]["filename"],"nested/demo.htm")
            self.assertIn("Before / after diff",(output/"audit.html").read_text())

if __name__ == "__main__":
    unittest.main()
