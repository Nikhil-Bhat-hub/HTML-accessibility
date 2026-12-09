from html.parser import HTMLParser
from bs4 import BeautifulSoup


class NestedAnchorDetector(HTMLParser):
    """Detect nested <a> start tags in the original source."""
    def __init__(self):
        super().__init__()
        self.anchor_depth = 0
        self.nested_lines = []

    def handle_starttag(self, tag, attrs):
        if tag.lower() == "a":
            if self.anchor_depth > 0:
                self.nested_lines.append(self.getpos()[0])
            self.anchor_depth += 1

    def handle_endtag(self, tag):
        if tag.lower() == "a" and self.anchor_depth > 0:
            self.anchor_depth -= 1


def _line(element):
    return getattr(element, "sourceline", None)


def _snippet(element):
    return str(element).replace("\n", " ")[:240]


def _has_accessible_name(anchor):
    if anchor.get("aria-label", "").strip():
        return True
    if anchor.get("title", "").strip():
        return True
    if anchor.get_text(" ", strip=True):
        return True
    for image in anchor.find_all("img"):
        if image.has_attr("alt") and image.get("alt", "").strip():
            return True
    return False


def scan_html(html, filename="uploaded.html"):
    soup = BeautifulSoup(html or "", "html.parser")
    issues = []
    images = soup.find_all("img")
    links = soup.find_all("a")

    for image in images:
        if not image.has_attr("alt"):
            issues.append({
                "type": "Missing image alt",
                "severity": "error",
                "message": "This image has no alt attribute. Add meaningful alternative text, or alt=\"\" if it is decorative.",
                "line": _line(image),
                "element": _snippet(image)
            })
        elif not image.get("alt", "").strip():
            issues.append({
                "type": "Empty alt text",
                "severity": "info",
                "message": "Empty alt text can be correct for decorative images. Confirm that this image does not convey important information.",
                "line": _line(image),
                "element": _snippet(image)
            })

    for anchor in links:
        href = anchor.get("href")
        missing_href = href is None or not href.strip()
        missing_name = not _has_accessible_name(anchor)
        if missing_href or missing_name:
            reasons = []
            if missing_href:
                reasons.append("missing or blank href")
            if missing_name:
                reasons.append("no accessible link name")
            issues.append({
                "type": "Empty or unnamed link",
                "severity": "error",
                "message": "Link has " + " and ".join(reasons) + ". Add a valid destination and meaningful link text or accessible name.",
                "line": _line(anchor),
                "element": _snippet(anchor)
            })

    detector = NestedAnchorDetector()
    try:
        detector.feed(html or "")
    except Exception:
        pass
    for line in detector.nested_lines:
        issues.append({
            "type": "Nested link",
            "severity": "warning",
            "message": "An anchor was opened inside another anchor. Nested links are invalid HTML; restructure the interactive elements.",
            "line": line,
            "element": "Nested <a> element (see source line)"
        })

    title = soup.find("title")
    if title is None or not title.get_text(strip=True):
        issues.append({
            "type": "Missing page title",
            "severity": "error",
            "message": "The page has no title element or its title is blank. Add a descriptive <title> inside <head>.",
            "line": _line(title) if title else None,
            "element": _snippet(title) if title else "<title> element not found"
        })

    return {
        "filename": filename,
        "title": title.get_text(" ", strip=True) if title and title.get_text(strip=True) else "Untitled page",
        "images_total": len(images),
        "links_total": len(links),
        "issues": issues
    }
