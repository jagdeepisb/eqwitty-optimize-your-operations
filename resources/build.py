"""Build the offline reading edition from the canonical Markdown. Requires Markdown 3.7."""
import argparse
from html import escape
from pathlib import Path
import posixpath
import re
from xml.etree import ElementTree as ET

import markdown

ROOT = Path(__file__).resolve().parents[1]
PAGES = {
    "methodology.md": ("method", "Operating method"),
    "models.md": ("models", "Model guide"),
    "examples/worked-example.md": ("cash", "Workshop cash decision"),
    "examples/operating-decisions.md": ("decisions", "Four operating decisions"),
    "templates/decision-record.md": ("worksheets", "Editable worksheets"),
    "research/sources.md": ("sources", "Research and sources"),
}


def section(path):
    anchor, title = PAGES[path]
    source = (ROOT / path).read_text(encoding="utf-8")
    # Keep source headings in order beneath the edition's single page title.
    body = source.split("\n", 1)[1]
    body = re.sub(r"^(#{2,5}) ", r"#\1 ", body, flags=re.MULTILINE)
    html = markdown.markdown(body, extensions=["tables", "fenced_code"])

    def relative(match):
        href = match.group(1)
        if "://" in href or href.startswith("#"):
            return match.group()
        target = posixpath.normpath(posixpath.join(posixpath.dirname(path), href))
        url = "#" + PAGES[target][0] if target in PAGES else "../" + target
        return 'href="' + url + '"'

    html = re.sub(r'href="([^"]+)"', relative, html)
    html = html.replace("<table>", '<div class="table-wrap" tabindex="0" role="region" aria-label="Scrollable data table"><table>')
    html = html.replace("</table>", "</table></div>")
    return f'<section id="{anchor}"><h2>{title}</h2>\n{html}\n</section>'


def render():
    prompt = escape((ROOT / "prompts/master.md").read_text(encoding="utf-8"))
    ns = "http://www.w3.org/2000/svg"
    ET.register_namespace("", ns)
    original = ET.parse(ROOT / "assets/banner-light.svg").getroot().find(f"{{{ns}}}g")
    original.set("fill", "currentColor")
    logo = ET.Element(f"{{{ns}}}svg", {"viewBox": "35 22 112 29", "width":"112", "height":"29",
                                       "aria-label":"eqwitty.", "role":"img"})
    logo.append(original)
    wordmark = ET.tostring(logo, encoding="unicode")
    links = "".join(f'<a href="#{key}">{label}</a>' for key, label in PAGES.values())
    sections = "\n".join(section(path) for path in PAGES)
    return f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Optimize Your Operations · eqwitty.</title><link rel="stylesheet" href="edition.css"></head>
<body><a class="skip" href="#main">Skip to content</a>
<header>{wordmark}<nav aria-label="Resource navigation"><a href="#method">Resource</a><a href="#ai-prompt">AI prompt</a></nav></header>
<main id="main"><div class="intro"><h1>Optimize your operations</h1>
<p>Decide which process change is worth testing. Reconcile demand and capacity, check the cash consequences, and agree what would stop a pilot.</p>
<nav class="toc" aria-label="Contents">{links}</nav></div>
<section id="ai-prompt"><h2>Master AI prompt</h2><label for="prompt">Copy the prompt into your assistant and add your decision and authorized records.</label>
<textarea id="prompt" rows="5" readonly>{prompt}</textarea><div class="actions"><button id="copy" type="button">Copy full prompt</button>
<a href="../prompts/master.md" download>Download Markdown</a><span id="copy-status" role="status"></span></div></section>
{sections}</main><footer>Original teaching materials by Eqwitty contributors, CC BY 4.0. Original code under MIT. Eqwitty branding reserved. <a href="../NOTICE.md">Rights and attribution</a></footer>
<script>
document.getElementById("copy").addEventListener("click", async () => {{
  const prompt = document.getElementById("prompt");
  const status = document.getElementById("copy-status");
  try {{
    await navigator.clipboard.writeText(prompt.value);
    status.textContent = "Full prompt copied.";
  }} catch {{
    prompt.focus(); prompt.select();
    status.textContent = "Full prompt selected. Use your device’s Copy command.";
  }}
}});
</script></body></html>
"""


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="Verify the committed edition without writing.")
    args = parser.parse_args()
    file = ROOT / "resources/index.html"
    output = render()
    if args.check:
        if not file.exists() or file.read_text(encoding="utf-8") != output:
            parser.exit(1, "Reading edition is stale. Run python resources/build.py.\n")
    else:
        file.write_text(output, encoding="utf-8")
