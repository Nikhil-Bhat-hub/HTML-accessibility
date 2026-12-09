import re
from rule_registry import Rule, register

NAMED = {"black":"#000000","white":"#ffffff","red":"#ff0000","blue":"#0000ff","green":"#008000","gray":"#808080","grey":"#808080","yellow":"#ffff00"}

def rgb(value):
    v = value.strip().lower()
    v = NAMED.get(v,v)
    if re.fullmatch(r"#[0-9a-f]{3}",v):
        v = "#" + "".join(c*2 for c in v[1:])
    if re.fullmatch(r"#[0-9a-f]{6}",v):
        return tuple(int(v[i:i+2],16)/255 for i in (1,3,5))
    m = re.fullmatch(r"rgb\(\s*(\d+)\s*,\s*(\d+)\s*,\s*(\d+)\s*\)",v)
    if m and all(int(x)<=255 for x in m.groups()):
        return tuple(int(x)/255 for x in m.groups())
    return None

def luminance(color):
    r,g,b = (c/12.92 if c<=0.04045 else ((c+0.055)/1.055)**2.4 for c in color)
    return .2126*r+.7152*g+.0722*b

def contrast_ratio(a,b):
    x,y = sorted((luminance(a),luminance(b)))
    return (y+.05)/(x+.05)

def check(s):
    for e in s.select("[style]"):
        if not e.get_text(strip=True):
            continue
        styles = dict((k.strip().lower(),v.strip()) for k,v in (p.split(":",1) for p in e["style"].split(";") if ":" in p))
        fg = rgb(styles.get("color",""))
        bg = rgb(styles.get("background-color",styles.get("background","")))
        if fg is None or bg is None or "background-image" in styles or "opacity" in styles:
            continue
        ratio = contrast_ratio(fg,bg)
        if ratio < 4.5:
            yield e, f"Inline contrast {ratio:.2f}:1 is below 4.5:1 (normal text threshold)."

register(Rule("COLOR001","warning","[style]","Choose foreground/background colors with at least 4.5:1 contrast for normal text.","Low colour contrast",check))
