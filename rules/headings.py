from rule_registry import Rule, register

def check(s):
    previous = 0
    for e in s.select("h1,h2,h3,h4,h5,h6"):
        level = int(e.name[1])
        if level > previous + 1:
            yield e, f"Heading jumps from level {previous} to {level}."
        previous = level

register(Rule("HEAD001","warning","h1,h2,h3,h4,h5,h6","Use sequential heading levels reflecting document structure.","Heading hierarchy",check))
