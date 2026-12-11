"""Convert manuscript.md to PDF via weasyprint."""
import re
from pathlib import Path

import markdown
from weasyprint import HTML

BASE_DIR = Path(__file__).parent
INPUT = "manuscript.md"
OUTPUT = "output/manuscript.pdf"

CSS = """
@page {
    size: letter;
    margin: 2.5cm;
    @bottom-center { content: counter(page); font-size: 10pt; }
}
body {
    font-family: "Times New Roman", Times, serif;
    font-size: 11pt;
    line-height: 1.55;
    color: #000;
}
h1 { font-size: 16pt; text-align: center; margin-bottom: 0.5em; }
h2 { font-size: 14pt; margin-top: 1.5em; }
h3 { font-size: 12pt; margin-top: 1.2em; }
h2, h3 { page-break-after: avoid; }
p { text-align: justify; margin-bottom: 0.8em; }
p.ref { text-align: left; overflow-wrap: anywhere; }
table {
    border-collapse: collapse;
    width: 100%;
    margin: 1em 0;
    font-size: 9pt;
    line-height: 1.3;
}
tr { page-break-inside: avoid; }
th, td {
    border: 1px solid #000;
    padding: 3px 5px;
    text-align: left;
    white-space: nowrap;
}
th { background-color: #f0f0f0; font-weight: bold; }
hr { border: none; border-top: 1px solid #ccc; margin: 1.5em 0; }
sup { font-size: 0.8em; }
img { max-width: 100%; height: auto; margin: 0.5em 0 1em; }
.keep { page-break-inside: avoid; }
.keep img { display: block; max-height: 8.6cm; margin: 0.5em auto 1.5em; }
"""

md_text = (BASE_DIR / INPUT).read_text(encoding="utf-8")
html_body = markdown.markdown(md_text, extensions=["tables", "smarty"])
html_body = re.sub(r"<p>(?=\[\d+\] )", '<p class="ref">', html_body)
# a caption stays on the page of its table or figure
html_body = re.sub(r"<p><strong>Table \d+\.</strong>.*?</table>|<p><strong>Figure \d+\.</strong>.*?<img[^>]*></p>",
                   lambda m: f'<div class="keep">{m.group()}</div>', html_body, flags=re.S)

html_doc = f"""<!DOCTYPE html>
<html lang="en">
<head><meta charset="utf-8"><style>{CSS}</style></head>
<body>{html_body}</body>
</html>"""

(BASE_DIR / OUTPUT).parent.mkdir(exist_ok=True)
HTML(string=html_doc, base_url=str(BASE_DIR)).write_pdf(BASE_DIR / OUTPUT)
print(f"PDF generated: {OUTPUT}")
