from dataclasses import dataclass
from typing import Callable

@dataclass(frozen=True)
class Rule:
    rule_id: str
    severity: str
    selector: str
    fix_suggestion: str
    name: str
    check: Callable

REGISTRY = {}

def register(rule):
    if rule.rule_id in REGISTRY:
        raise ValueError("Duplicate rule ID: " + rule.rule_id)
    REGISTRY[rule.rule_id] = rule
    return rule
