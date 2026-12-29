from pathlib import Path
import sys, json, csv, html

root = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(root / "lib"))
from cli import TASKS, sample, params

out = []
groups = {}
for n, t in sorted(TASKS.items()):
    g = t["group"]
    p = root / "scripts" / g
    p.mkdir(exist_ok=True, parents=True)
    groups.setdefault(g, []).append(n)
    sh = p / (n + ".sh")
    bat = sh.with_suffix(".bat")
    sh.write_text(
        """#!/usr/bin/env bash
set -eu
here="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)"
exec python3 "$here/../../lib/cli.py" """
        + n
        + ' "$@"\n'
    )
    sh.chmod(0o755)
    bat.write_bytes(
        (
            """@echo off
setlocal DisableDelayedExpansion
where py >nul 2>nul
if errorlevel 1 goto fallback
py -3 "%~dp0../../lib/cli.py" """
            + n
            + """ %*
exit /b %errorlevel%
:fallback
python "%~dp0../../lib/cli.py" """
            + n
            + """ %*
exit /b %errorlevel%
"""
        )
        .replace("/", "\\")
        .replace("\n", "\r\n")
        .encode()
    )
    out.append(
        dict(
            name=n,
            category=g,
            risk=t["risk"],
            description=t["note"],
            arguments=" ".join(params(t)),
            operation=" ".join(t["cmd"]),
            linux="scripts/" + g + "/" + sample(n)[2:],
            windows="scripts\\" + g + "\\" + sample(n, True),
        )
    )
for g, ns in groups.items():
    (root / "scripts" / g / "README.md").write_text(
        "# "
        + g
        + "\n\nUse --help from this folder. Change commands below preview only.\n\n"
        + "\n".join(
            "## "
            + n
            + "\n\n"
            + TASKS[n]["note"]
            + "\n\n```\n"
            + sample(n)
            + "\n"
            + sample(n, True)
            + "\n```\n"
            for n in ns
        )
    )
(root / "SCRIPT-INDEX.json").write_text(json.dumps(out, indent=2))
with (root / "SCRIPT-INDEX.csv").open("w", newline="") as f:
    w = csv.DictWriter(f, list(out[0]))
    w.writeheader()
    w.writerows(out)
(root / "SCRIPT-INDEX.md").write_text(
    "# Task reference\n\n"
    + "\n".join(
        "## "
        + t["name"]
        + "\n\n"
        + t["description"]
        + "\n\n`"
        + t["operation"]
        + "`\n\n```\n"
        + t["linux"]
        + "\n"
        + t["windows"]
        + "\n```\n"
        for t in out
    )
)
(root / "SCRIPT-INDEX.html").write_text(
    """<!doctype html><html lang=en><meta charset=utf-8><meta name=viewport content="width=device-width,initial-scale=1"><title>Platform toolkit · Command reference</title>
<style>*{box-sizing:border-box}body{margin:auto;background:#f4f6fb;color:#112246;font:16px/1.5 system-ui;max-width:1180px}header{background:#001d6c;color:white;padding:36px}h1{font-size:clamp(26px,5vw,44px);margin:8px 0}nav{position:sticky;top:0;padding:14px;background:#e0ebff;display:flex;gap:8px;flex-wrap:wrap}input,select,button{font:inherit;border:1px solid #b4c5e3;padding:9px;max-width:100%}input{flex:1;min-width:150px}button{background:#0043ce;color:white;cursor:pointer}article{background:white;margin:14px;padding:20px;border-left:4px solid #0f62fe;overflow-wrap:anywhere}small{color:#334b73}code{display:block;padding:12px;background:#edf5ff;margin:10px 0;white-space:pre-wrap}h2{font-size:21px;margin:5px 0}strong{color:#993200}footer{padding:20px}button:hover{background:#002d9c}</style>
<header>PLATFORM ENGINEERING &nbsp; / &nbsp; FIELD GUIDE<h1>Command reference</h1>Run examples from the extracted project root. Replace sample values. Change commands open in preview mode.</header>
<nav><input id=q placeholder="Search commands or tools" aria-label=Search><select id=category aria-label=Category><option value="">All categories</option></select><select id=os aria-label=System><option value=linux>Linux / macOS</option><option value=windows>Windows CMD</option></select><select id=risk aria-label=Operation><option value="">All operations</option><option>read</option><option>change</option><option>delete</option></select></nav>
<footer id=count></footer><main></main>
<script>const tasks="""
    + json.dumps(out).replace("<", "\\u003c")
    + """;
const $=s=>document.querySelector(s),group=$('#category');for(let g of [...new Set(tasks.map(t=>t.category))].sort())group.add(new Option(g,g));
function draw(){let m=$('main');m.replaceChildren();for(let t of tasks){if(group.value&&group.value!==t.category||$('#risk').value&&$('#risk').value!==t.risk||!JSON.stringify(t).toLowerCase().includes($('#q').value.toLowerCase()))continue;
let a=document.createElement('article');m.append(a);function add(tag,s){let x=document.createElement(tag);x.textContent=s;a.append(x);return x}add('small',t.category+'   /   '+t.risk.toUpperCase());add('h2',t.name);add('div',t.description);let c=add('code',t[$('#os').value]);let b=add('button','Copy example');b.onclick=async()=>{try{await navigator.clipboard.writeText(c.textContent);b.textContent='Copied'}catch{let r=document.createRange();r.selectNodeContents(c);getSelection().removeAllRanges();getSelection().addRange(r);b.textContent='Use Ctrl/Cmd + C'}}}$('#count').textContent=m.children.length+' of '+tasks.length+' commands'}
document.querySelector('nav').oninput=draw;draw()</script></html>"""
)
print(len(out))
