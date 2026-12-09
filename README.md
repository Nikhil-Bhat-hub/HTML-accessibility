AccessCheck – HTML Accessibility Quick Audit
AccessCheck is a web-based prototype that scans one or more HTML pages for common accessibility issues. It is built with Python, Flask, BeautifulSoup, HTML, CSS, and JavaScript.

The application reports findings page by page, calculates accessibility scores, and creates a downloadable CSV report.
Features
- Upload one or multiple .html or .htm files.
- Detect images that do not have an alt attribute.
- Detect empty or unnamed links.
- Detect missing or blank page titles.
- Warn about nested anchor (<a>) elements.
- Report empty alt="" values as informational findings because they may be appropriate for decorative images.
- Display the detected issues and HTML element snippets in a dashboard.
- Show page-wise and overall accessibility scores.
- Download the audit results as a CSV file.
Project Structure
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
Requirements
- Python 3.9 or later
- pip
- Visual Studio Code or another Python editor
- A modern web browser
Installation and Setup (Windows)
1. Download or extract the AccessCheck project.
2. Open the AccessCheck folder in Visual Studio Code.
3. Open the integrated terminal.
4. Create a virtual environment:
   python -m venv venv
5. Activate the environment:
   venv\Scripts\activate
6. Install the required packages:
   python -m pip install -r requirements.txt
7. Start the Flask application:
   python app.py
8. Open the following address in your browser:
   http://127.0.0.1:5000
If the python command is not recognized
Try the Windows Python launcher:
py -m venv venv
venv\Scripts\activate
py -m pip install -r requirements.txt
py app.py
PowerShell activation note
If PowerShell prevents virtual-environment activation, use Command Prompt in the VS Code terminal, or run this in PowerShell for the current terminal session:
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\venv\Scripts\Activate.ps1
How to Use
1. Start the application and open http://127.0.0.1:5000.
2. Click Choose HTML files.
3. Browse to the sample_html folder or select your own HTML files.
4. Select one or more .html or .htm files.
5. Click Scan my pages.
6. Review the overall score and page-by-page findings.
7. Expand a page result to inspect issue descriptions, source line information when available, and the related HTML element.
8. Click Download CSV report to export the audit results.
Included Sample HTML Files
The sample_html folder contains three pages for testing:
File	Example content
page1.html	Missing image alt attribute, empty link, and missing page title
page2.html	An image with empty alt text and an empty link
page3.html	A page with a title, descriptive image alt text, and named links


These files let you test the application before scanning your own HTML pages.
Accessibility Checks
Check	What AccessCheck reports
Missing image alt	An <img> element without an alt attribute
Empty or unnamed link	An anchor with a blank/missing href or no accessible name
Missing page title	A missing <title> element or a blank title
Nested links	An anchor element nested inside another anchor
Empty alt text	An image with alt="", reported as informational


Important: Empty alt text is not always an accessibility error. It is commonly used for decorative images so screen readers can ignore them. A person should check whether the image is decorative or conveys meaningful information.
Scoring Method
The current prototype uses an example equal-weight scoring rule:
Score = (Passed checks / Total checks) × 100
Each image, link, and page title is counted as one check.
- An image missing its alt attribute fails one check.
- An empty or unnamed link fails one check.
- A missing or blank page title fails one check.
- Empty alt="" is informational and does not reduce the score.
- Nested links are warnings and do not reduce the score.
The assignment description does not provide a specific numerical scoring formula. If your instructor or hackathon organizer supplies one, update scoring.py to use that exact rule.
Technologies Used
Technology	Role
Python	Application logic
Flask	Web server, routing, and file uploads
BeautifulSoup4	HTML parsing and element detection
HTML	Dashboard structure
CSS	Dashboard appearance and layout
JavaScript	File-selection display and form interaction
CSV	Exporting scan results


Limitations
- This is a basic quick-audit prototype, not a complete WCAG conformance checker.
- It checks only the accessibility conditions listed above.
- It cannot determine automatically whether alternative text is meaningful or accurate.
- Empty alt text needs context to decide whether it is appropriate.
- BeautifulSoup may repair malformed HTML during parsing, and exact source line information may not always be available.
- The local Flask development server is intended for demonstration and testing, not production deployment.
Future Enhancements
- Add more WCAG-related accessibility checks.
- Suggest possible fixes for detected issues.
- Generate PDF reports.
- Store and compare previous audit results.
- Improve malformed HTML and nested-link diagnostics.
- Add more detailed accessibility guidance for each finding.
References
- Python Documentation
- Flask Documentation
- BeautifulSoup Documentation
- MDN HTML Documentation
- W3C Web Accessibility Initiative
- Web Content Accessibility Guidelines (WCAG)
Project Information
- Project: AccessCheck – HTML Accessibility Quick Audit
- Project type: Hackathon prototype
- Backend: Python and Flask
- HTML parser: BeautifulSoup4
- Frontend: HTML, CSS, and JavaScript


