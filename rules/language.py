import re
from rule_registry import Rule, register

def check(s):
    e = s.find("html")
    if e is None or not re.fullmatch(r"[A-Za-z]{2,8}(?:-[A-Za-z0-9]{1,8})*", e.get("lang","").strip()):
        yield e, "Missing or malformed document language."

register(Rule("LANG001","error","html","Set lang to the actual document language, e.g. en.","Language issue",check))
