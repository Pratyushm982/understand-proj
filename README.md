<h1 align="center">UnderstandProj</h1>

<h4 align="center">A <a href="https://docs.claude.com/en/docs/claude-code/skills">Claude Code skill</a> that teaches you any project in plain, ADHD-friendly language and leaves you study notes.</h4>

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

Open a project, type `/understand-proj`, and Claude explains how it works the way a patient friend would: what it's for, how the parts fit together, and how each main part was built and why. It reads the docs first, then the code, and writes a set of notes into a `Learn/` folder you can come back to. No buzzwords, short chunks, everyday comparisons. Big projects get the main topics only, so the notes stay finishable.

## Key Features

* **Docs first, then code** — reads the README, docs and plans to learn what the project is *meant* to do, then follows the code from where it starts
* **Plain language** — every technical word is explained once in one sentence and collected in a glossary; no "leverage", "robust" or "seamless"
* **Sized to the project** — small projects are covered file by file; medium ones by main flows; large ones by their 4-7 main topics, with the rest listed in one line each
* **Real code, explained** — short snippets from your actual files with the path, followed by a plain walk-through
* **The "why", not just the "what"** — each topic says why it was probably built that way, and marks guesses as guesses
* **Notes you keep** — a start-here map, one note per topic, a glossary, and "check yourself" questions with hidden answers
* **Focus mode** — pass a part (`/understand-proj the login flow`) to go deep on just that
* **Read-only** — it never changes, runs or installs anything in your project; it only adds the `Learn/` folder

## How To Use

You'll need [Claude Code](https://docs.claude.com/en/docs/claude-code/overview), [Git](https://git-scm.com) and Python 3.8+ (Python is only used for a small file-counting script).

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
| `/understand-proj` | A tour of the whole project, plus notes in `Learn/` |
| `/understand-proj the payment flow` | Just enough big picture, then a deep dive into that part |
| "explain this project to me" | Same as the first row: Claude picks the skill up on its own |

After the first pass, ask follow-ups in the chat ("explain topic 3 again", "quiz me"). Useful answers get added to the notes.

## What You Get

```
Learn/
├── 00-start-here.md     # what it is in 3 lines, the big-picture map, one run start to finish, reading order
├── 01-<topic>.md        # one note per main topic, in the order to read them
├── 02-<topic>.md
├── ...
└── glossary.md          # every technical word, in plain English
```

Each topic note follows the same shape, so you always know where you are: **what it's for → an everyday comparison → how it works step by step → the real code → how it connects → why it was built this way → check yourself → the short version.**

## Project Structure

```
understand-proj/
├── SKILL.md                     # the instructions Claude follows
├── references/
│   ├── teaching-style.md        # the plain-language rules, with before/after examples
│   └── notes-template.md        # templates for every file in Learn/
└── scripts/
    └── scan_project.py          # maps a project: docs, entry points, languages, size tier
```

## License

MIT — see [LICENSE](LICENSE).
