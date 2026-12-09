from bs4 import BeautifulSoup
from scoring import issue_penalty
from rule_registry import REGISTRY
import rules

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



def scan_html(html, filename="uploaded.html"):
    soup = BeautifulSoup(html or "", "html.parser")
    issues = []
    for rule in REGISTRY.values():
        for element, message in rule.check(soup):
            issue = {"rule_id":rule.rule_id,"type":rule.name,"severity":rule.severity,
                     "selector":rule.selector,"fix_suggestion":rule.fix_suggestion,
                     "message":message,"line":_line(element) if element is not None else None,
                     "css_path":_css_path(element) if element is not None else rule.selector+" (expected; missing)",
                     "element":_snippet(element) if element is not None else ""}
            issue["penalty"] = issue_penalty(issue)
            issues.append(issue)
    title = soup.find("title")
    return {"filename":filename,"title":title.get_text(strip=True) if title and title.get_text(strip=True) else "Untitled page",
            "images_total":len(soup.select("img")),"links_total":len(soup.select("a")),"issues":issues}
