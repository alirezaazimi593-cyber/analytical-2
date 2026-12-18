"""Build the self-contained reading copy with Pandoc, HTML5 and native MathML."""
from pathlib import Path
import re
import subprocess
import sys
import tempfile

docs = Path(__file__).resolve().parents[1] / "docs"
origin = "https://github.com/alirezaazimi593-cyber/analytical-2/blob/main/"
main = (docs / "STIFFNESS_SATURATION.md").read_text(encoding="utf-8")
title, body = main.split("\n", 1)
parts = [body]
links = {}
for i, letter in enumerate("ABCDEF", 178):
    file = next(docs.glob(str(i) + "_*.md"))
    links[file.name] = "#proof-" + letter
    head, text = file.read_text(encoding="utf-8").split("\n", 1)
    heading = head.split(" — ", 1)[1]
    parts.append("# Appendix " + letter + ". " + heading + " {#proof-" + letter + "}\n" + text)

def link(match):
    path = match.group(1)
    if path.startswith("http") or path.endswith(".svg"):
        return match.group(0)
    url = links.get(path, origin + (path[3:] if path.startswith("../") else "docs/" + path))
    return "](" + url + ")"

text = re.sub(r"\]\(([^)\n]+)\)", link, "\n\n".join(parts))
text = re.sub(r"\\tag\{([^}]+)\}", r"\\quad (\\mathrm{\1})", text)
text = text.replace(r"\boxed{", "{")
text = re.sub(r"\\fint", r"\\mathop{\\rlap{\\text{–}}\\int}", text)
text = re.sub(r"\n\$\$\n(.*?)\n\$\$", r"\n\n$$\n\1\n$$\n", text, flags=re.S)
style = """<style>
:root{color-scheme:light;--ink:#172d40;--green:#126458}*{box-sizing:border-box}
html{background:#f3f6f8;color:var(--ink)}
body{font:18px/1.68 Georgia,'Times New Roman',serif;margin:0 auto;padding:3rem clamp(1.2rem,5vw,5rem);
background:white;max-width:1060px;overflow-wrap:anywhere}
h1,h2,h3,nav,figcaption,table{font-family:system-ui,sans-serif}
h1{font-size:1.88rem;line-height:1.21;letter-spacing:-.035em;margin-top:3em;border-top:4px solid var(--green);padding-top:1em}
h1.title{font-size:clamp(2.1rem,4.1vw,3.55rem);margin-top:0;line-height:1.13}
h2{margin:2.15em 0 .7em;font-size:1.38rem;line-height:1.32;color:var(--green)}
h3{font-size:1.1rem}a{color:#075e66;text-underline-offset:.15em}
nav{padding:.8em 1.4em;background:#eef6f4;border-left:4px solid var(--green);font-size:.96rem}
nav ul{list-style-type:none;padding-left:0}nav ul ul{padding-left:1em}nav li{margin:.2em 0}
nav a{text-decoration:none}nav a:hover{text-decoration:underline}
math[display=block]{display:block;overflow-x:auto;margin:1.1em 0;padding:.8em .2em;background:#f5f8fa;text-align:center}
figure{margin:2em 0}img,svg{max-width:100%;height:auto}figcaption{font-size:.9rem;line-height:1.5}
table{width:100%;font-size:.92rem;border-collapse:collapse}th,td{padding:.7em;text-align:left;border-bottom:1px solid #c1d5d5}
th{background:#e7f3f2}
@media print{body{font-size:11pt;padding:0}h1:not(.title){break-before:page}h2,h3{break-after:avoid}
math[display=block],figure,tr{break-inside:avoid}a{text-decoration:none;color:inherit}nav{display:none}}
</style>"""
with tempfile.TemporaryDirectory() as tmp:
    header = Path(tmp) / "style.html"
    header.write_text(style, encoding="utf-8")
    cmd = [sys.argv[1] if len(sys.argv)>1 else "pandoc", "-f",
           "markdown+tex_math_dollars+implicit_figures",
           "--to=html5", "--standalone", "--mathml", "--embed-resources",
           "--toc", "--toc-depth=2", "--metadata=title:"+title[2:].strip(),
           "--metadata=lang:en", "--include-in-header="+str(header), "--wrap=none"]
    result = subprocess.run(cmd,cwd=docs,input=text.encode("utf-8"),stdout=subprocess.PIPE,
                            stderr=subprocess.PIPE,check=True)
    if result.stderr:
        print(result.stderr.decode("utf-8"))
    html = result.stdout.decode("utf-8")
    assert 'src="data:image/svg' in html or '<svg' in html
    assert html.count("<math ") > 300 and "$" not in html
    assert all('id="proof-'+letter+'"' in html for letter in "ABCDEF")
    (docs/"STIFFNESS_SATURATION.html").write_bytes(result.stdout)
    print("MathML expressions:",html.count("<math "), "bytes:",len(result.stdout))
