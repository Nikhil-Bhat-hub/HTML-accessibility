# AccessCheck — HTML Accessibility Quick Audit

A Flask and BeautifulSoup hackathon project for static HTML accessibility auditing. [Hosted demo](https://html-accessibility.onrender.com) (deployment may lag this branch).

## Features by update

1. Initial prototype: multi-file HTML upload, image alt, link, nested anchor and title checks, dashboard and CSV.
2. Weighted scoring: configurable deductions, decorative-image rule and CSS-style element paths.
3. Final update: extensible rule registry, heading hierarchy, form labels, main landmarks, document language, inline colour contrast, recursive folder auditing, JSON and standalone HTML reports, and safe auto-fix previews.

## Installation

Requires Python 3.9+.

```bash
python -m pip install -r requirements.txt
python app.py
```

Open http://127.0.0.1:5000 and upload HTML files. The dashboard and CSV include rule IDs, severity, CSS paths, penalties and suggested fixes. Set SECRET_KEY before public deployment.

## Recursive folder audit

```bash
python folder_audit.py examples --output audit_output --lang en
```

Replace examples with your folder. All nested .html and .htm files are scanned; symlink files and the output directory are excluded. Output:
- audit_output/audit.json: structured findings, scores and auto-fix previews.
- audit_output/audit.html: self-contained offline report with embedded CSS and escaped before/after diffs.

The folder workflow runs locally via CLI, not via a server-side arbitrary path input. Source files are never overwritten.

## Registry and weights

Each Rule has rule_id, severity, selector, fix_suggestion, name and a check callback yielding element/message pairs. Add a module under rules/ and import it in rules/__init__.py. Configure weights by rule name in config.json and restart.

| ID | Check | Severity | Deduction |
|---|---|---|---:|
| TITLE001 | Missing/blank title | error | 5 |
| ALT001 | Missing alt | error | 2 |
| ALT002 | Invalid empty alt | error | 2 |
| LINK001 | Empty/unnamed link | error | 3 |
| LINK002 | Nested link | warning | 1 |
| HEAD001 | Skipped heading levels | warning | 2 |
| FORM001 | Missing form label | error | 3 |
| LAND001 | Missing/multiple main landmarks | warning | 2 |
| LANG001 | Missing/malformed document lang | error | 2 |
| COLOR001 | Low inline contrast | warning | 3 |

Score = max(0, 100 - sum of finding weights). Overall score is the rounded mean of page scores; failed scans score zero. Paths use nth-of-type segments; missing elements show expected locations.

### Decorative images
Exactly empty alt is accepted only for images explicitly marked role=presentation, role=none or aria-hidden=true, without nonblank title/aria-label/aria-labelledby, tabindex, usemap or link/button/label ancestry. Authors must confirm actual decorative meaning.

### New checks
Heading levels should not jump upwards by more than one. Form labels support unique for/id, valid aria-labelledby references, aria-label and wrapping labels. Main landmark check flags missing or multiple main elements/roles. Language check uses a simplified language-tag syntax heuristic, not a full BCP 47 validator.

### WCAG contrast
Convert sRGB channels to linear values: c/12.92 if c <= 0.04045, otherwise ((c+0.055)/1.055)^2.4. Relative luminance L = 0.2126R + 0.7152G + 0.0722B. Contrast = (Llighter + 0.05)/(Ldarker + 0.05). The checker uses the conservative normal-text threshold 4.5:1 for explicit inline foreground/background pairs, supporting hex, integer rgb() and selected named colours. It does not calculate inherited styles, alpha, gradients, external CSS or large-text exceptions.

## Auto-fix demonstration

The preview adds missing alt="" only to explicitly decorative images and adds a missing document lang only when the user supplies the actual language via --lang. No informative alt or language is guessed. The HTML report shows a unified diff, and JSON includes before and after text. Example:

```diff
-<html>
+<html lang="en">
-<img src="decoration.png" role="presentation">
+<img alt="" role="presentation" src="decoration.png"/>
```

BeautifulSoup serialization may also normalize markup; review the diff before applying it.

## Module layout

| File | Responsibility |
|---|---|
| app.py | Flask routes and uploads |
| scanner.py | Run registered rules and build findings |
| rule_registry.py | Rule interface and registration |
| rules/basic.py | Original title, alt and link checks |
| rules/headings.py | Heading hierarchy |
| rules/forms.py | Label association |
| rules/landmarks.py | Main landmark |
| rules/language.py | Document language |
| rules/contrast.py | WCAG luminance and contrast |
| config.json / scoring.py | Weighted scoring |
| folder_audit.py | Recursive CLI |
| auto_fix.py | Non-destructive fix preview |
| report.py / report_exports.py | CSV, JSON and standalone HTML |
| templates/ / static/ | Responsive web UI |
| examples/before.html | Final update demonstration |
| test_audit.py / test_final_audit.py | Regression tests |

Original page1.html, page2.html and page3.html remain available for testing.

## Tests

```bash
python -m unittest -v
```

## Limitations

Static quick audit, not WCAG certification. Browser rendering, dynamic DOM, actual image meaning, full accessible-name computation and complete CSS cascade require manual or browser-based testing. The existing Flask upload/report workflow is intended for a demo, not confidential multi-user production use.

Reference: https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html
