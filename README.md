<h1 align="center">UnderstandProj</h1>

<h4 align="center">A <a href="https://docs.claude.com/en/docs/claude-code/skills">Claude Code skill</a> that teaches you any project in plain, ADHD-friendly language and writes it all up in one easy-to-read PDF.</h4>

<p align="center">
  <img src="https://img.shields.io/badge/Claude%20Code-skill-d97757.svg" alt="Claude Code skill">
  <img src="https://img.shields.io/badge/Python-3.8%2B-blue.svg" alt="Python 3.8+">
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-MIT-green.svg" alt="License"></a>
</p>

<p align="center">
  <a href="#summary">Summary</a> •
  <a href="#key-features">Key Features</a> •
  <a href="#how-to-use">How To Use</a> •
  <a href="#what-you-get">What You Get</a> •
  <a href="#project-structure">Project Structure</a> •
  <a href="#license">License</a>
</p>

## Summary

Open a project, type `/understand-proj`, and Claude explains how it works the way a patient friend would: what it's for, how the parts fit together, and how each main part was built and why. It reads the docs first, then the code, and writes **one document** that reads top to bottom in plain language. No buzzwords, no quizzes, short chunks, and examples or everyday comparisons only where they actually help. Big projects get their main parts only, so the document stays readable.

## Key Features

* **One readable PDF** — a single `<project>-explained.pdf` with page numbers and bookmarks, not a folder of notes
* **One folder for everything** — set a folder once and the PDFs from all your projects land there
* **Docs first, then code** — reads the README, docs and plans to learn what the project is *meant* to do, then follows the code from where it starts
* **Plain language** — every technical word is explained once in one sentence and collected in a "Words used" table at the end
* **Examples when they help** — a worked example with real numbers, or an everyday comparison, only where it makes an idea easier
* **Sized to the project** — small projects are covered file by file, medium ones by their main flows, large ones by their 4-7 main parts
* **Real code, explained** — short snippets from your actual files with the path, followed by a plain walk-through
* **The "why", not just the "what"** — each part says why it was probably built that way, and marks guesses as guesses
* **Read-only** — it never changes, runs or installs anything in your project; you can even send the document to a separate folder

## How To Use

You'll need [Claude Code](https://docs.claude.com/en/docs/claude-code/overview), [Git](https://git-scm.com) and Python 3.8+ (no packages to install). The PDF is made with Chrome, Edge, Chromium or Brave, whichever you have; without one you get a web page you can print to PDF.

Install it as a personal skill:

```bash
# macOS / Linux
git clone https://github.com/Pratyushm982/understand-proj ~/.claude/skills/understand-proj

# Windows (PowerShell)
git clone https://github.com/Pratyushm982/understand-proj "$env:USERPROFILE\.claude\skills\understand-proj"
```

Or, to share it with everyone working on one repository, clone it into that repository's `.claude/skills/understand-proj` instead.

Then open Claude Code in any project folder and type:

| You type | What happens |
|---|---|
| `/understand-proj` | A full explainer of the project, saved as `<project>-explained.pdf` |
| `/understand-proj the payment flow` | Just enough big picture, then a deep dive into that part |
| "explain this project to me, save it in D:\Notes" | Same, but this one PDF goes to the folder you name |
| "/understand-proj always save in D:\Notes" | Same, and every later PDF, from any project, goes there too |

Until you set a folder, PDFs are saved in the project itself. The setting lives in `~/.claude/understand-proj/`, along with the text drafts used to update a PDF later.

After that, ask about any part in the chat ("explain the maths part more simply"). Useful answers get added to the document.

## What You Get

One PDF, in this order:

1. **What it is**: one short paragraph
2. **The big picture**: the main parts and a small diagram of how they connect
3. **What happens when you run it**: one real use, step by step
4. **One section per main part**: what it's for, how it works, real code explained, why it was built that way
5. **How it all fits together**, **Other parts, briefly**, **Worth knowing**, and **Words used**

## Project Structure

```
understand-proj/
├── SKILL.md                     # the instructions Claude follows
├── references/
│   ├── teaching-style.md        # the plain-language rules, with before/after examples
│   └── doc-template.md          # the shape of the explainer document
└── scripts/
    ├── scan_project.py          # maps a project: docs, entry points, languages, size tier
    └── make_pdf.py              # lays the document out as a PDF and saves it in the right folder
```

## License

MIT — see [LICENSE](LICENSE).
