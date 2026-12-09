import csv


def save_csv_report(results, output_path):
    with open(output_path, "w", newline="", encoding="utf-8-sig") as csvfile:
        writer = csv.writer(csvfile)
        writer.writerow([
            "Page", "Page title", "Page score", "Issue",
            "Severity", "Details", "Line", "HTML element"
        ])

        for page in results:
            if not page.get("issues"):
                writer.writerow([
                    page.get("filename", ""),
                    page.get("title", ""),
                    page.get("score", 100),
                    "No issues found", "success", "", "", ""
                ])
                continue

            for issue in page["issues"]:
                writer.writerow([
                    page.get("filename", ""),
                    page.get("title", ""),
                    page.get("score", ""),
                    issue.get("type", ""),
                    issue.get("severity", ""),
                    issue.get("message", ""),
                    issue.get("line") or "Not available",
                    issue.get("element", "")
                ])
