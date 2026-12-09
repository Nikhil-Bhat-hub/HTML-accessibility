import json
from pathlib import Path

with Path(__file__).with_name("config.json").open(encoding="utf-8") as config:
    WEIGHTS = json.load(config)["weights"]


def issue_penalty(issue):
    return WEIGHTS.get(issue.get("type"), 0)


def calculate_score(page):
    if any(issue.get("type") == "Scan error" for issue in page.get("issues", [])):
        return 0
    return max(0, 100 - sum(issue_penalty(issue) for issue in page.get("issues", [])))


def overall_score(results):
    return round(sum(calculate_score(page) for page in results) / len(results)) if results else 100
