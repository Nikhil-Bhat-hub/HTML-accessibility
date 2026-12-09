import json
from html import escape
from pathlib import Path
from scoring import overall_score

def export_reports(pages, output):
    output = Path(output)
    output.mkdir(parents=True,exist_ok=True)
    data = {"overall_score":overall_score(pages),"pages":pages}
    (output/"audit.json").write_text(json.dumps(data,indent=2,ensure_ascii=False),encoding="utf-8")
    parts = ['<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width"><title>AccessCheck report</title><style>body{font:16px system-ui;max-width:1000px;margin:2rem auto;padding:1rem;background:#f3f6fb;color:#17243b}section{background:white;padding:1.5rem;margin:1rem 0;border-radius:12px}pre{white-space:pre-wrap;overflow-wrap:anywhere}li{margin:1rem 0}</style><h1>AccessCheck audit report</h1>',f'<p>Overall score: {data["overall_score"]}%</p>']
    for page in pages:
        parts.append(f'<section><h2>{escape(page["filename"])} — {page["score"]}%</h2><ul>')
        for i in page["issues"]:
            parts.append('<li>'+escape(f'{i.get("rule_id","")} | {i["type"]} | {i["severity"]} | -{i.get("penalty",0)} points')+'<p>'+escape(i["message"])+'</p><p>Path: '+escape(i.get("css_path",""))+'</p><p>Fix: '+escape(i.get("fix_suggestion",""))+'</p></li>')
        parts.append('</ul>')
        if page.get("auto_fix",{}).get("changes"):
            parts.append('<h3>Before / after diff</h3><pre>'+escape(page["auto_fix"]["diff"])+'</pre>')
        parts.append('</section>')
    parts.append('</html>')
    (output/"audit.html").write_text("".join(parts),encoding="utf-8")
