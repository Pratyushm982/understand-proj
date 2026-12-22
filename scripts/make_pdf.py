#!/usr/bin/env python3
"""Turn the explainer draft (markdown) into a nicely laid out PDF in the right folder.

Usage:
  python make_pdf.py <draft.md> --name <project-name> --project <project-path> [--out <folder>] [--replace]
  python make_pdf.py --set-folder <folder>     save every future document in this folder
  python make_pdf.py --show-folder             print the saved folder, if any

Where the PDF goes: --out, else the saved folder, else the project folder.
Needs Chrome, Edge, Chromium or Brave to print the PDF. No Python packages needed.
The draft is kept in ~/.claude/understand-proj/drafts/ so the document can be updated later.
"""
import argparse
import html
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

HOME = Path.home() / ".claude" / "understand-proj"
SETTINGS = HOME / "settings.json"
DRAFTS = HOME / "drafts"

CSS = """
@page { size: A4; margin: 20mm 18mm 20mm 18mm;
        @bottom-center { content: counter(page) " / " counter(pages); font: 9pt "Segoe UI", Arial, sans-serif; color: #777; } }
body { font: 11pt/1.6 "Segoe UI", "Helvetica Neue", Arial, sans-serif; color: #222; margin: 0; }
h1 { font-size: 23pt; line-height: 1.25; margin: 0 0 14pt; color: #12355b; }
h2 { font-size: 16pt; line-height: 1.3; margin: 26pt 0 8pt; padding-bottom: 4pt; border-bottom: 1.5pt solid #d5dfe9; color: #12355b; }
h3 { font-size: 12.5pt; margin: 16pt 0 5pt; color: #1f4e79; }
h4, h5, h6 { font-size: 11pt; margin: 12pt 0 4pt; }
h1, h2, h3, h4, h5, h6 { break-after: avoid; break-inside: avoid; }
p { margin: 0 0 8pt; orphans: 3; widows: 3; }
p.lead { break-after: avoid; }
ul, ol { margin: 0 0 9pt; padding-left: 20pt; }
li { margin-bottom: 4pt; }
li > ul, li > ol { margin: 4pt 0 0; }
code { font-family: Consolas, "SF Mono", Menlo, "DejaVu Sans Mono", monospace; font-size: 9.5pt; background: #eef2f6; padding: 1pt 3pt; border-radius: 3pt; overflow-wrap: anywhere; }
pre { background: #f5f7fa; border: 0.75pt solid #d5dfe9; border-radius: 4pt; padding: 8pt 10pt; margin: 6pt 0 11pt; white-space: pre-wrap; overflow-wrap: anywhere; line-height: 1.4; break-inside: avoid; }
pre code { background: none; padding: 0; font-size: 8.8pt; }
pre.wide { white-space: pre; }
blockquote { margin: 8pt 0 11pt; padding: 7pt 12pt; background: #f3f7fb; border-radius: 4pt; color: #444; }
blockquote p:last-child { margin-bottom: 0; }
table { border-collapse: collapse; width: 100%; margin: 6pt 0 12pt; font-size: 10pt; }
th, td { border: 0.75pt solid #d5dfe9; padding: 5pt 7pt; text-align: left; vertical-align: top; }
th { background: #eaf0f6; }
thead { display: table-header-group; }
tr { break-inside: avoid; }
hr { display: none; }
a { color: #1f5f99; }
"""

ITEM = re.compile(r"^(\s*)([-*+]|\d+[.)])\s+(.*)$")
HEADING = re.compile(r"^(#{1,6})\s+(.*?)\s*#*$")
FENCE = re.compile(r"^\s*(`{3,}|~{3,})")
RULE = re.compile(r"^\s*([-*_])(\s*\1){2,}\s*$")
TABLE_LINE = re.compile(r"^\s*\|?\s*:?-+:?\s*(\|\s*:?-+:?\s*)*\|?\s*$")


def inline(text):
    """Bold, italics, code and links inside one block of text."""
    kept = []

    def keep(markup):
        kept.append(markup)
        return f"\x00{len(kept) - 1}\x00"

    text = re.sub(r"(`+)(.+?)\1", lambda m: keep(f"<code>{html.escape(m.group(2).strip())}</code>"), text)
    text = re.sub(r"\\([\\`*_{}\[\]()#+\-.!|<>~])", lambda m: keep(html.escape(m.group(1))), text)
    text = html.escape(text, quote=False)

    def link(m):
        label, url = m.group(1), m.group(2)
        if re.match(r"https?://", url):
            return keep(f'<a href="{html.escape(html.unescape(url))}">') + label + keep("</a>")
        return label

    text = re.sub(r"!?\[([^\]]*)\]\(([^)\s]+)[^)]*\)", link, text)
    text = re.sub(r"\*\*(?=\S)(.+?)(?<=\S)\*\*", r"<strong>\1</strong>", text)
    text = re.sub(r"(?<![\w*])\*(?=[^\s*])(.+?)(?<=[^\s*])\*(?![\w*])", r"<em>\1</em>", text)
    text = re.sub(r"(?<!\w)_(?=[^\s_])(.+?)(?<=[^\s_])_(?!\w)", r"<em>\1</em>", text)
    while "\x00" in text:
        text = re.sub(r"\x00(\d+)\x00", lambda m: kept[int(m.group(1))], text)
    return text


def cells(line):
    line = line.strip()
    line = line[1:] if line.startswith("|") else line
    line = line[:-1] if line.endswith("|") and not line.endswith("\\|") else line
    parts, current, in_code, i = [], "", False, 0
    while i < len(line):
        if line[i] == "\\" and line[i + 1:i + 2] == "|":
            current += "|"
            i += 2
            continue
        if line[i] == "`":
            in_code = not in_code
        if line[i] == "|" and not in_code:
            parts.append(current.strip())
            current = ""
        else:
            current += line[i]
        i += 1
    return parts + [current.strip()]


def indent_of(line):
    return len(line) - len(line.lstrip())


def is_table(lines, i):
    return "|" in lines[i] and i + 1 < len(lines) and "|" in lines[i + 1] and TABLE_LINE.match(lines[i + 1])


def starts_block(lines, i):
    line = lines[i]
    return bool(FENCE.match(line) or HEADING.match(line) or RULE.match(line) or ITEM.match(line)
                or line.lstrip().startswith(">") or is_table(lines, i))


def blocks(lines, tight=False):
    out, i = [], 0
    while i < len(lines):
        line = lines[i]
        if not line.strip():
            i += 1
            continue
        fence = FENCE.match(line)
        if fence:
            mark, pad, body = fence.group(1), indent_of(line), []
            i += 1
            while i < len(lines) and not re.match(rf"^\s*{re.escape(mark[0])}{{{len(mark)},}}\s*$", lines[i]):
                body.append(lines[i][min(pad, indent_of(lines[i])):])
                i += 1
            i += 1
            longest = max((len(b) for b in body), default=0)
            # Long lines wrap in code but would wreck a text diagram, so shrink to fit instead.
            attrs = f' class="wide" style="font-size:{max(5.0, 8.8 * 92 / longest):.1f}pt"' if 92 < longest <= 150 else ""
            inner = ' style="font-size:inherit"' if attrs else ""
            out.append(f"<pre{attrs}><code{inner}>{html.escape(chr(10).join(body))}</code></pre>")
            continue
        heading = HEADING.match(line)
        if heading:
            n = len(heading.group(1))
            out.append(f"<h{n}>{inline(heading.group(2))}</h{n}>")
            i += 1
            continue
        if RULE.match(line):
            out.append("<hr>")
            i += 1
            continue
        if line.lstrip().startswith(">"):
            body = []
            while i < len(lines) and lines[i].lstrip().startswith(">"):
                body.append(re.sub(r"^\s*>\s?", "", lines[i]))
                i += 1
            out.append(f"<blockquote>{blocks(body)}</blockquote>")
            continue
        if is_table(lines, i):
            head = cells(line)
            i += 2
            rows = []
            while i < len(lines) and "|" in lines[i] and lines[i].strip():
                rows.append((cells(lines[i]) + [""] * len(head))[:len(head)])
                i += 1
            out.append("<table><thead><tr>" + "".join(f"<th>{inline(c)}</th>" for c in head) + "</tr></thead><tbody>"
                       + "".join("<tr>" + "".join(f"<td>{inline(c)}</td>" for c in r) + "</tr>" for r in rows)
                       + "</tbody></table>")
            continue
        item = ITEM.match(line)
        if item:
            base, ordered = len(item.group(1)), item.group(2)[0].isdigit()
            start = int(re.match(r"\d+", item.group(2)).group()) if ordered else 1
            entries = []
            while i < len(lines):
                m = ITEM.match(lines[i])
                if not m or len(m.group(1)) > base + 1 or len(m.group(1)) < base or m.group(2)[0].isdigit() != ordered:
                    break
                body, width = [m.group(3)], m.start(3)
                i += 1
                while i < len(lines):
                    if not lines[i].strip():
                        nxt = next((l for l in lines[i:] if l.strip()), "")
                        if indent_of(nxt) <= base:
                            break
                        body.append("")
                    elif indent_of(lines[i]) > base:
                        body.append(lines[i][min(width, indent_of(lines[i])):])
                    elif starts_block(lines, i) or not body[-1].strip():
                        break
                    else:
                        body.append(lines[i])
                    i += 1
                entries.append(f"<li>{blocks(body, tight=True)}</li>")
                j = i
                while j < len(lines) and not lines[j].strip():
                    j += 1
                if j < len(lines) and ITEM.match(lines[j]):
                    i = j
            tag = "ol" if ordered else "ul"
            out.append(f"<{tag}{f' start={start}' if start != 1 else ''}>{''.join(entries)}</{tag}>")
            continue
        body = [line.strip()]
        i += 1
        while i < len(lines) and lines[i].strip() and not starts_block(lines, i):
            body.append(lines[i].strip())
            i += 1
        text = inline(" ".join(body))
        # "What this does:" should stay on the same page as the thing it introduces.
        lead = ' class="lead"' if body[-1].endswith(":") else ""
        out.append(text if tight and not out else f"<p{lead}>{text}</p>")
    return "\n".join(out)


def to_html(markdown, title):
    body = blocks(markdown.replace("\r\n", "\n").expandtabs(4).split("\n"))
    return (f'<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><title>{html.escape(title)}</title>'
            f"<style>{CSS}</style></head><body>{body}</body></html>")


def find_browsers():
    found = []
    for base in filter(None, (os.environ.get(v) for v in ("PROGRAMFILES", "PROGRAMFILES(X86)", "LOCALAPPDATA"))):
        for rel in ("Google/Chrome/Application/chrome.exe", "Microsoft/Edge/Application/msedge.exe",
                    "BraveSoftware/Brave-Browser/Application/brave.exe", "Chromium/Application/chrome.exe"):
            found.append(Path(base) / rel)
    for app in ("Google Chrome", "Microsoft Edge", "Brave Browser", "Chromium"):
        found.append(Path(f"/Applications/{app}.app/Contents/MacOS/{app}"))
    for name in ("google-chrome", "google-chrome-stable", "chromium", "chromium-browser", "microsoft-edge", "brave-browser"):
        if shutil.which(name):
            found.append(Path(shutil.which(name)))
    return [p for p in found if p.is_file()]


def print_pdf(page, pdf, work):
    """Try each browser until one writes a PDF. Returns True on success."""
    for n, browser in enumerate(find_browsers()):
        cmd = [str(browser), "--headless=new", "--disable-gpu", "--no-first-run", "--disable-extensions",
               f"--user-data-dir={work / f'profile{n}'}", "--no-pdf-header-footer",
               "--generate-pdf-document-outline", f"--print-to-pdf={pdf}", page.as_uri()]
        try:
            subprocess.run(cmd, capture_output=True, timeout=90)
        except (OSError, subprocess.TimeoutExpired):
            pass
        if pdf.is_file() and pdf.read_bytes()[:5] == b"%PDF-":
            return True
    return False


def saved_folder():
    try:
        return json.loads(SETTINGS.read_text(encoding="utf-8-sig")).get("output_folder")
    except FileNotFoundError:
        return None
    except (OSError, ValueError, AttributeError) as e:
        sys.exit(f"Can't read {SETTINGS}: {e}. Fix it, or run --set-folder again.")


def main():
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser(description="Turn the explainer draft into a PDF.")
    ap.add_argument("draft", nargs="?")
    ap.add_argument("--name", help="project name, used for the file name")
    ap.add_argument("--project", help="project folder, used when no other folder is set")
    ap.add_argument("--out", help="folder for this one document")
    ap.add_argument("--replace", action="store_true", help="replace an existing PDF of the same name")
    ap.add_argument("--set-folder", metavar="FOLDER")
    ap.add_argument("--show-folder", action="store_true")
    a = ap.parse_args()

    if a.set_folder:
        folder = Path(a.set_folder).expanduser().resolve()
        folder.mkdir(parents=True, exist_ok=True)
        HOME.mkdir(parents=True, exist_ok=True)
        SETTINGS.write_text(json.dumps({"output_folder": str(folder)}, indent=2, ensure_ascii=False), encoding="utf-8")
        print(f"Every document will now be saved in: {folder}")
        return
    if a.show_folder:
        print(saved_folder() or "No folder saved: documents go in the project folder.")
        return
    if not (a.draft and a.name):
        ap.error("give the draft file and --name")

    target = a.out or saved_folder() or a.project
    if not target:
        ap.error("no folder to save in: give --project or --out, or run --set-folder")
    folder = Path(target).expanduser().resolve()
    name = re.sub(r'[<>:"/\\|?*\x00-\x1f]+', "-", a.name).strip(" .-") or "project"
    final = folder / f"{name}-explained.pdf"
    if final.exists() and not a.replace:
        sys.exit(f"Already exists: {final}\nAsk the user, then run again with --replace.")

    markdown = Path(a.draft).read_text(encoding="utf-8-sig")
    folder.mkdir(parents=True, exist_ok=True)
    DRAFTS.mkdir(parents=True, exist_ok=True)
    kept = DRAFTS / f"{name}.md"
    kept.write_text(markdown, encoding="utf-8")

    with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) if sys.version_info >= (3, 10) \
            else tempfile.TemporaryDirectory() as tmp:
        work = Path(tmp).resolve()
        page, pdf = work / "page.html", work / "out.pdf"
        page.write_text(to_html(markdown, f"{name}, explained"), encoding="utf-8")
        ok = print_pdf(page, pdf, work)
        if not ok:
            final = final.with_suffix(".html")
        try:
            shutil.copyfile(pdf if ok else page, final)
        except PermissionError:
            sys.exit(f"Can't write {final}. If it's open in a PDF reader, close it and run this again.")
    if ok:
        print(f"PDF saved: {final}")
    else:
        print(f"No browser could make the PDF, so a web page was saved instead: {final}\n"
              "Open it in any browser and use Print > Save as PDF.")
    print(f"Draft kept for later updates: {kept}")


if __name__ == "__main__":
    main()
