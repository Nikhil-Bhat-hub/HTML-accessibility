from difflib import unified_diff
from bs4 import BeautifulSoup
from rules.basic import decorative

def preview_fixes(html, language=None):
    soup = BeautifulSoup(html,"html.parser")
    changes = []
    root = soup.find("html")
    if language and root and not root.get("lang","").strip():
        root["lang"] = language
        changes.append("LANG001: set user-supplied document language")
    for e in soup.select("img:not([alt])"):
        if decorative(e):
            e["alt"] = ""
            changes.append("ALT001: add empty alt to explicitly decorative image")
    after = str(soup) if changes else html
    diff = "".join(unified_diff(html.splitlines(keepends=True),after.splitlines(keepends=True),fromfile="before.html",tofile="after.html"))
    return {"changes":changes,"before":html,"after":after,"diff":diff}
