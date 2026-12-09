from bs4 import BeautifulSoup
from scoring import issue_penalty


def _line(element):
    return getattr(element, "sourceline", None)


def _snippet(element):
    return str(element).replace("\n", " ")[:240]


def _css_path(element):
    parts = []
    while element is not None and element.name != "[document]":
        index = 1 + len(element.find_previous_siblings(element.name))
        parts.append(f"{element.name}:nth-of-type({index})")
        element = element.parent
    return " > ".join(reversed(parts))


def _is_decorative(image):
    # Conservative explicit-marker rule; visual meaning still needs human review.
    role = image.get("role", "").strip().lower()
    marked = role in {"presentation", "none"} or image.get("aria-hidden", "").lower() == "true"
    named = any(image.get(attr, "").strip() for attr in ("aria-label", "aria-labelledby", "title"))
    interactive = image.find_parent(["a", "button", "label"]) is not None
    return marked and not named and not interactive and not image.has_attr("tabindex") and not image.has_attr("usemap")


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
                "css_path": _css_path(image),
                "element": _snippet(image)
            })
        elif not image.get("alt", "").strip() and not (image.get("alt") == "" and _is_decorative(image)):
            issues.append({
                "type": "Invalid empty alt",
                "severity": "error",
                "message": "Provide meaningful alt text, or explicitly mark a genuinely decorative image with role=presentation, role=none or aria-hidden=true and alt=\"\".",
                "line": _line(image),
                "css_path": _css_path(image),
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
                "css_path": _css_path(anchor),
                "element": _snippet(anchor)
            })

    for anchor in links:
        if anchor.find_parent("a") is not None:
            issues.append({
                "type": "Nested link",
                "severity": "warning",
                "message": "An anchor was opened inside another anchor. Nested links are invalid HTML; restructure the interactive elements.",
                "line": _line(anchor),
                "css_path": _css_path(anchor),
                "element": _snippet(anchor)
            })

    title = soup.find("title")
    if title is None or not title.get_text(strip=True):
        issues.append({
            "type": "Missing page title",
            "severity": "error",
            "message": "The page has no title element or its title is blank. Add a descriptive <title> inside <head>.",
            "line": _line(title) if title else None,
            "css_path": _css_path(title) if title else "html > head > title (expected; missing)",
            "element": _snippet(title) if title else "<title> element not found"
        })

    for issue in issues:
        issue["penalty"] = issue_penalty(issue)

    return {
        "filename": filename,
        "title": title.get_text(" ", strip=True) if title and title.get_text(strip=True) else "Untitled page",
        "images_total": len(images),
        "links_total": len(links),
        "issues": issues
    }
