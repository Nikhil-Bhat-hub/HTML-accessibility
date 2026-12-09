from rule_registry import Rule, register

def check(s):
    mains = s.select('main,[role="main"]')
    if not mains:
        yield s.find("body"), "No main landmark."
    for e in mains[1:]:
        yield e, "Multiple main landmarks; review visibility and structure."

register(Rule("LAND001","warning",'main,[role="main"]',"Provide one main landmark for primary content.","Landmark issue",check))
