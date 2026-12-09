from rule_registry import Rule, register

def decorative(e):
    marked = e.get("role", "").strip().lower() in {"presentation", "none"} or e.get("aria-hidden", "").lower() == "true"
    return marked and not any(e.get(a, "").strip() for a in ("aria-label", "aria-labelledby", "title")) and not e.find_parent(["a", "button", "label"]) and not e.has_attr("tabindex") and not e.has_attr("usemap")

def missing_alt(s):
    for e in s.select("img:not([alt])"):
        yield e, "Image has no alt attribute."

def empty_alt(s):
    for e in s.select("img[alt]"):
        if not e["alt"].strip() and not (e["alt"] == "" and decorative(e)):
            yield e, "Blank alt is not explicitly decorative."

def links(s):
    for e in s.select("a"):
        named = any(e.get(a, "").strip() for a in ("aria-label", "title")) or e.get_text(strip=True) or any(i.get("alt", "").strip() for i in e.select("img"))
        if not e.get("href", "").strip() or not named:
            yield e, "Link lacks a destination or accessible name."

def nested(s):
    for e in s.select("a a"):
        yield e, "Nested anchor."

def title(s):
    e = s.find("title")
    if e is None or not e.get_text(strip=True):
        yield e, "Missing or blank page title."

for args in [
    ("ALT001","error","img:not([alt])","Add meaningful alt, or empty alt for explicitly decorative images.","Missing image alt",missing_alt),
    ("ALT002","error","img[alt]","Provide meaningful alt or mark genuinely decorative images.","Invalid empty alt",empty_alt),
    ("LINK001","error","a","Provide a destination and accessible name.","Empty or unnamed link",links),
    ("LINK002","warning","a a","Separate nested links.","Nested link",nested),
    ("TITLE001","error","title","Add a descriptive title in head.","Missing page title",title),
]:
    register(Rule(*args))
