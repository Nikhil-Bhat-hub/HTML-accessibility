# AccessCheck – HTML Accessibility Quick Audit

A Flask + BeautifulSoup prototype that scans uploaded HTML pages for:
- Images missing an `alt` attribute
- Empty or unnamed links
- Missing or blank page titles
- Nested anchor tags (warning)
- Empty `alt=""` values (informational only)

## Project structure

```text
AccessCheck/
├── app.py
├── scanner.py
├── scoring.py
├── report.py
├── sample_html/
│   ├── page1.html
│   ├── page2.html
│   └── page3.html
├── uploads/
├── reports/
├── templates/
│   ├── index.html
│   └── dashboard.html
├── static/
│   ├── style.css
│   └── script.js
├── requirements.txt
└── README.md
```

## Requirements
Python 3.9 or later.

## Run on Windows / VS Code

Open the `AccessCheck` folder in VS Code, then open Terminal.

```bash
python -m venv venv
venv\Scripts\activate
python -m pip install -r requirements.txt
python app.py
```

Open `http://127.0.0.1:5000` in your browser.

If `python` does not work on Windows, try `py` instead:

```bash
py -m pip install -r requirements.txt
py app.py
```

## Try the included examples

1. In the dashboard, click **Choose HTML files**.
2. Open the `sample_html` folder.
3. Select `page1.html`, `page2.html`, and `page3.html`.
4. Click **Scan my pages**.
5. Expand each page in the results to inspect findings.
6. Click **Download CSV report** to save the report.

## Prototype scoring rule

The assignment brief did not include a numeric scoring formula. This project uses an equal-weight example rule:

`Score = (Passed checks / Total checks) × 100`

Each image, link, and page title is one check. Missing alt, empty/unnamed links, and missing titles fail checks. Empty alt is informational because it is often correct for decorative images. Nested links are warnings and do not lower the score. Change `scoring.py` if your event provides a different formula.

## Notes

This is a basic quick audit, not a full WCAG compliance checker. BeautifulSoup's HTML parser is tolerant and may repair malformed HTML; exact source locations are not always available. The Flask development server is intended for local testing only. Before public deployment, configure a secure secret key, production server, CSRF protection, file cleanup, and appropriate security controls.
