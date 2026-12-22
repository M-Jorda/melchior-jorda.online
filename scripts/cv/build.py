#!/usr/bin/env python3
"""Génère public/assets/Melchior_Jorda_AI_Engineer_{EN,FR,ES}.pdf avec un Chromium headless.
Usage : python3 scripts/cv/build.py  (variable CHROME pour imposer le binaire)."""
import glob, html, os, pathlib, subprocess, sys, tempfile
sys.dont_write_bytecode = True
from content import CV

ROOT = pathlib.Path(__file__).resolve().parents[2]
CHROME = os.environ.get("CHROME") or sorted(glob.glob(os.path.expanduser(
    "~/.cache/ms-playwright/chromium-*/chrome-linux*/chrome")))[-1]
e = html.escape
CSS = """@page{size:A4;margin:14mm 15mm}
body{font:10pt/1.42 Inter,'Segoe UI',Arial,sans-serif;color:#1a1a1a;margin:0}
h1,h2{font-family:Georgia,'DejaVu Serif',serif;font-weight:400;margin:0}
h1{font-size:25pt}h2{font-size:13.5pt;margin:12px 0 5px;break-after:avoid}
p{margin:4px 0}ul{margin:3px 0 6px;padding-left:16px}li{margin:1.5px 0;break-inside:avoid}
a{color:#1a4fb4}.p{break-inside:avoid}"""

def pairs(items, sep=" "):
    return "<ul>" + "".join(f"<li><b>{e(a)}</b>{sep}{e(b)}</li>" for a, b in items) + "</ul>"

def page(code, c):
    h = c["h"]
    projects = ""
    for name, date, url, bullets in c["projects"]:
        link = f' · <a href="https://{url}">{url}</a>' if url else ""
        projects += f'<div class="p"><p><b>{e(name)}</b> · {e(date)}{link}</p><ul>' + "".join(f"<li>{e(b)}</li>" for b in bullets) + "</ul></div>"
    job, when, what = c["job"]
    return f"""<!doctype html><html lang="{code.lower()}"><meta charset="utf-8"><title>Melchior Jorda — CV {e(c['title'])}</title><style>{CSS}</style>
<h1>Melchior Jorda</h1>
<p><a href="mailto:jorda.j.fr@gmail.com">jorda.j.fr@gmail.com</a> · <a href="https://melchior-jorda.online">melchior-jorda.online</a> · <a href="https://www.linkedin.com/in/melchior-jorda-354a31270">LinkedIn</a> · <a href="https://github.com/M-Jorda">GitHub: M-Jorda</a></p>
<p><b>{e(c['title'])}</b> · {e(c['place'])} · {e(c['avail'])}</p>
<h2>{e(h[0])}</h2><p>{e(c['profile'])}</p>
<h2>{e(h[1])}</h2>{pairs(c['skills'])}
<h2>{e(h[2])}</h2>{projects}
<h2>{e(h[3])}</h2><p><b>{e(job)}</b> · {e(when)} · {e(what)}</p>
<h2>{e(h[4])}</h2>{pairs(c['stack'])}
<h2>{e(h[5])}</h2>{pairs(c['edu'], ' — ')}
<h2>{e(h[6])}</h2><p>{e(c['lang'])}</p></html>"""

with tempfile.TemporaryDirectory() as tmp:
    for code, c in CV.items():
        src = pathlib.Path(tmp, f"{code}.html")
        src.write_text(page(code, c), encoding="utf-8")
        out = ROOT / "public/assets" / f"Melchior_Jorda_AI_Engineer_{code}.pdf"
        subprocess.run([CHROME, "--headless", "--disable-gpu", "--no-pdf-header-footer",
                        f"--print-to-pdf={out}", src.as_uri()], check=True, capture_output=True)
        print(out.name)
