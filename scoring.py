def _failed_checks(page):
    issues = page.get("issues", [])
    missing_alt = sum(issue.get("type") == "Missing image alt" for issue in issues)
    empty_links = sum(issue.get("type") == "Empty or unnamed link" for issue in issues)
    missing_title = any(issue.get("type") == "Missing page title" for issue in issues)
    return missing_alt + empty_links + int(missing_title)


def calculate_score(page):
    """
    Prototype equal-weight rule:
    Each image, link, and page title is one check.
    Missing alt, empty/unnamed link, and missing title fail a check.
    Empty alt is informational; nested links are warnings.
    """
    total_checks = page.get("images_total", 0) + page.get("links_total", 0) + 1
    if total_checks <= 0:
        return 100
    failed = min(_failed_checks(page), total_checks)
    return round((total_checks - failed) / total_checks * 100)


def overall_score(results):
    total_checks = sum(
        page.get("images_total", 0) + page.get("links_total", 0) + 1
        for page in results
    )
    total_failed = sum(_failed_checks(page) for page in results)
    if total_checks <= 0:
        return 100
    return round(max(0, (total_checks - min(total_failed, total_checks)) / total_checks * 100))
