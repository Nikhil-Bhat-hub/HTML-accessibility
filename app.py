import os
from pathlib import Path
from flask import Flask, render_template, request, redirect, url_for, flash, send_file
from werkzeug.utils import secure_filename

from scanner import scan_html
from scoring import calculate_score, overall_score
from report import save_csv_report

BASE_DIR = Path(__file__).resolve().parent
UPLOAD_DIR = BASE_DIR / "uploads"
REPORT_DIR = BASE_DIR / "reports"
ALLOWED_EXTENSIONS = {"html", "htm"}
MAX_FILE_SIZE = 10 * 1024 * 1024

UPLOAD_DIR.mkdir(parents=True, exist_ok=True)
REPORT_DIR.mkdir(parents=True, exist_ok=True)

app = Flask(__name__)
app.config["SECRET_KEY"] = os.environ.get("SECRET_KEY", "dev-only-secret-key")
app.config["MAX_CONTENT_LENGTH"] = MAX_FILE_SIZE


def allowed_file(filename):
    return "." in filename and filename.rsplit(".", 1)[1].lower() in ALLOWED_EXTENSIONS


def unique_upload_path(filename):
    safe_name = secure_filename(filename) or "uploaded.html"
    candidate = UPLOAD_DIR / safe_name
    counter = 1
    while candidate.exists():
        candidate = UPLOAD_DIR / f"{Path(safe_name).stem}_{counter}{Path(safe_name).suffix}"
        counter += 1
    return candidate


@app.route("/", methods=["GET"])
def index():
    return render_template("index.html")


@app.route("/scan", methods=["POST"])
def scan():
    files = request.files.getlist("html_files")
    if not files or not any(file and file.filename for file in files):
        flash("Please choose at least one HTML file.")
        return redirect(url_for("index"))

    results = []
    for uploaded in files:
        if not uploaded or not uploaded.filename:
            continue
        if not allowed_file(uploaded.filename):
            flash(f"Skipped {uploaded.filename}: only .html and .htm files are accepted.")
            continue

        destination = unique_upload_path(uploaded.filename)
        try:
            uploaded.save(destination)
            html = destination.read_text(encoding="utf-8", errors="replace")
            page = scan_html(html, destination.name)
            page["score"] = calculate_score(page)
            results.append(page)
        except Exception as exc:
            results.append({
                "filename": destination.name,
                "title": "Unable to scan",
                "images_total": 0,
                "links_total": 0,
                "issues": [{
                    "type": "Scan error",
                    "severity": "error",
                    "message": f"Could not process this file: {exc}",
                    "line": None,
                    "element": ""
                }],
                "score": 0
            })

    if not results:
        flash("No valid HTML files were scanned. Please select .html or .htm files.")
        return redirect(url_for("index"))

    report_path = REPORT_DIR / "accessibility_audit.csv"
    save_csv_report(results, report_path)

    return render_template(
        "dashboard.html",
        results=results,
        overall_score=overall_score(results),
        total_pages=len(results),
        total_issues=sum(len(page["issues"]) for page in results),
        total_images=sum(page["images_total"] for page in results),
        total_links=sum(page["links_total"] for page in results)
    )


@app.route("/download-report", methods=["GET"])
def download_report():
    report_path = REPORT_DIR / "accessibility_audit.csv"
    if not report_path.exists():
        flash("Run an audit before downloading the CSV report.")
        return redirect(url_for("index"))
    return send_file(
        report_path,
        as_attachment=True,
        download_name="accessibility_audit.csv",
        mimetype="text/csv"
    )


@app.errorhandler(413)
def file_too_large(_error):
    flash("Upload too large. The total request size must be under 10 MB.")
    return redirect(url_for("index"))


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=False)
