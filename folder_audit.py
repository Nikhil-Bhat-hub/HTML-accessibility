import argparse
from pathlib import Path
from scanner import scan_html
from scoring import calculate_score
from auto_fix import preview_fixes
from report_exports import export_reports

def audit_folder(folder, output, language=None):
    root = Path(folder).resolve()
    destination = Path(output).resolve()
    if not root.is_dir() or root == destination:
        raise ValueError("Choose an existing input folder and distinct output folder.")
    pages = []
    for path in sorted(root.rglob("*")):
        if path.is_symlink() or not path.is_file() or path.suffix.lower() not in {".html",".htm"} or destination in path.resolve().parents:
            continue
        name = path.relative_to(root).as_posix()
        try:
            html = path.read_text(encoding="utf-8",errors="replace")
            page = scan_html(html,name)
            page["auto_fix"] = preview_fixes(html,language)
        except Exception as exc:
            page = {"filename":name,"issues":[{"type":"Scan error","severity":"error","message":str(exc)}]}
        page["score"] = calculate_score(page)
        pages.append(page)
    export_reports(pages,destination)
    return pages

if __name__ == "__main__":
    p = argparse.ArgumentParser(description="Recursively audit HTML files")
    p.add_argument("folder")
    p.add_argument("--output",default="audit_output")
    p.add_argument("--lang",help="Actual document language for optional missing-lang fix preview")
    args = p.parse_args()
    pages = audit_folder(args.folder,args.output,args.lang)
    print(f"Audited {len(pages)} pages; reports in {args.output}")
