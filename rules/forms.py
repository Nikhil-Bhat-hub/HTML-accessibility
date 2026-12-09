from rule_registry import Rule, register

def check(s):
    for e in s.select("input,select,textarea"):
        if e.name == "input" and e.get("type","text").lower() in {"hidden","submit","reset","button","image"}:
            continue
        refs = e.get("aria-labelledby","").split()
        if refs:
            if all(len(s.find_all(id=r)) == 1 and s.find(id=r).get_text(strip=True) for r in refs):
                continue
            yield e, "aria-labelledby references missing, duplicate or empty labels."
            continue
        if e.get("aria-label","").strip():
            continue
        ident = e.get("id")
        if ident and len(s.find_all(id=ident)) == 1 and any(l.get_text(strip=True) for l in s.find_all("label", attrs={"for":ident})):
            continue
        parent = e.find_parent("label")
        if parent and parent.get_text(strip=True) and (not parent.has_attr("for") or parent["for"] == ident):
            continue
        yield e, "Form control has no associated accessible label."

register(Rule("FORM001","error","input,select,textarea","Associate a visible label using for/id or valid aria-labelledby.","Missing form label",check))
