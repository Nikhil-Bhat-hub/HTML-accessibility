# AccessCheck – HTML Accessibility Quick Audit
AccessCheck is a simple web-based prototype built with Python, Flask, and BeautifulSoup. It scans one or more HTML files and reports common accessibility issues.
Features
- Upload one or more .html or .htm files.
- Detect images that are missing an alt attribute.
- Identify empty or unnamed links.
- Detect missing or blank page titles.
- Warn about nested anchor (<a>) elements.
- Flag empty alt="" text as an informational finding. Empty alt text can be appropriate for decorative images.
- View findings for each page in a dashboard.
- See page-wise and overall accessibility scores.
- Download the audit results as a CSV report.
- View the HTML element and source line when available.
Note: This is a quick-audit prototype, not a complete WCAG conformance checker. BeautifulSoup can repair malformed HTML while parsing it, so exact source locations may not always be available.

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
- pip (Python package installer)
- A web browser
Installation and Setup (Windows / VS Code)
1. Open the project
Extract the project folder and open the AccessCheck folder in Visual Studio Code.
2. Create a virtual environment
Open the VS Code terminal and run:
python -m venv venv
3. Activate the virtual environment
For Windows Command Prompt or PowerShell:
venv\Scripts\activate
If PowerShell blocks script activation, use Command Prompt in VS Code, or run:
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\venv\Scripts\Activate.ps1
4. Install dependencies
python -m pip install -r requirements.txt
5. Start the application
python app.py
6. Open the dashboard
Open this address in your browser:
http://127.0.0.1:5000
If the python command is not recognized on Windows, try py instead:
py -m venv venv
venv\Scripts\activate
py -m pip install -r requirements.txt
py app.py
How to Use AccessCheck
1. Open the AccessCheck dashboard.
2. Click Choose HTML files.
3. Browse to the sample_html folder, or select your own HTML files.
4. Select one or more .html or .htm files.
5. Click Scan my pages.
6. Review the overall score and page-by-page findings.
7. Expand a page to view issue details, including the element and line number when available.
8. Click Download CSV report to save the results.
Included Sample Files
The sample_html folder contains three example pages:
- page1.html – demonstrates missing image alt text, an empty link, and a missing page title.
- page2.html – demonstrates an empty link and an image with empty alt text.
- page3.html – demonstrates a page with descriptive image alt text, named links, and a page title.
Use these files to test the scanner before uploading your own pages.
Scoring Rule
The assignment description does not specify a numerical scoring formula. This prototype therefore uses an example equal-weight scoring rule:
Score = (Passed checks / Total checks) × 100
Each image, link, and page title is treated as one check.
- An image without an alt attribute fails its check.
- An empty or unnamed link fails its check.
- A missing or blank page title fails its check.
- An empty alt="" value is informational and does not reduce the score because it may correctly identify a decorative image.
- Nested links are reported as warnings and do not reduce the score.
If your hackathon or instructor provides a different scoring formula, update scoring.py to match it.
Technologies Used
Technology	Purpose
Python	Main programming language
Flask	Web application and routing
BeautifulSoup4	HTML parsing and element detection
HTML	Dashboard page structure
CSS	Dashboard styling
JavaScript	File selection and basic form interaction
CSV	Exporting audit results


Limitations
- The scanner checks a small set of common HTML accessibility issues only.
- It does not perform a complete WCAG audit.
- It does not evaluate whether alt text is meaningful or accurate.
- Empty alt text is not automatically an error; context determines whether it is appropriate.
- Source line numbers may be unavailable for some parsed elements.
- The Flask development server is intended for local demonstration and testing, not public production deployment.
Future Enhancements
- Add more WCAG-related checks.
- Provide suggested fixes for detected issues.
- Generate downloadable PDF reports.
- Add report history and comparison between scans.
- Improve malformed HTML and nested-link diagnostics.
Team / Project
Project Name: AccessCheck – HTML Accessibility Quick Audit
Project Type: Hackathon Prototype
Backend: Python + Flask
HTML Parser: BeautifulSoup4


