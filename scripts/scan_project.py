#!/usr/bin/env python3
"""Map a project so it can be taught: docs, source files by language, entry points, size tier.

Usage: python scan_project.py [project-path]

Reads file names and counts lines only. Runs nothing from the project.
"""
import os
import sys
from collections import defaultdict

SKIP_DIRS = {
    ".git", ".hg", ".svn", "node_modules", "bower_components", "vendor", "venv", ".venv", "env",
    "__pycache__", ".mypy_cache", ".pytest_cache", ".tox", "dist", "build", "out", "target", "bin", "obj",
    ".next", ".nuxt", ".svelte-kit", ".output", ".cache", ".parcel-cache", "coverage", ".gradle", ".idea",
    ".vscode", ".pio", ".turbo", "Pods", "DerivedData", "Learn", ".dart_tool", "site-packages",
}

LANGS = {
    ".py": "Python", ".js": "JavaScript", ".mjs": "JavaScript", ".cjs": "JavaScript", ".jsx": "JavaScript (React)",
    ".ts": "TypeScript", ".tsx": "TypeScript (React)", ".vue": "Vue", ".svelte": "Svelte", ".astro": "Astro",
    ".html": "HTML", ".css": "CSS", ".scss": "SCSS", ".sass": "SCSS", ".less": "LESS",
    ".c": "C", ".h": "C/C++ header", ".hpp": "C/C++ header", ".cpp": "C++", ".cc": "C++", ".ino": "Arduino",
    ".cs": "C#", ".java": "Java", ".kt": "Kotlin", ".swift": "Swift", ".m": "Objective-C", ".go": "Go",
    ".rs": "Rust", ".rb": "Ruby", ".php": "PHP", ".dart": "Dart", ".lua": "Lua", ".r": "R", ".jl": "Julia",
    ".scala": "Scala", ".ex": "Elixir", ".exs": "Elixir", ".sh": "Shell", ".ps1": "PowerShell", ".bat": "Batch",
    ".sql": "SQL", ".gd": "GDScript", ".ipynb": "Jupyter notebook", ".sol": "Solidity", ".zig": "Zig",
}

DOC_EXT = {".md", ".mdx", ".rst", ".txt", ".adoc"}
MANIFESTS = {
    "package.json", "requirements.txt", "pyproject.toml", "setup.py", "Pipfile", "environment.yml",
    "Cargo.toml", "go.mod", "pom.xml", "build.gradle", "build.gradle.kts", "Gemfile", "composer.json",
    "pubspec.yaml", "platformio.ini", "CMakeLists.txt", "Makefile", "Dockerfile", "docker-compose.yml",
    "docker-compose.yaml", "tsconfig.json", "vite.config.ts", "vite.config.js", "next.config.js",
    "next.config.mjs", "next.config.ts", "angular.json", "project.godot", "app.json", "manifest.json",
    "wrangler.toml", "vercel.json", "netlify.toml", ".env.example", "Package.swift",
}
ENTRY_NAMES = {
    "main", "index", "app", "server", "cli", "__main__", "manage", "run", "start", "program", "application",
    "wsgi", "asgi", "bot", "game", "page", "layout", "sketch",
}


def count_lines(path):
    try:
        with open(path, "rb") as f:
            return sum(1 for _ in f)
    except OSError:
        return 0


def tier(n):
    if n < 25:
        return "small", "cover every meaningful file"
    if n <= 150:
        return "medium", "cover the main flows and the 5-8 most important parts"
    return "large", "cover only the 4-7 main topics; list the rest briefly"


def main():
    root = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else ".")
    if not os.path.isdir(root):
        sys.exit(f"Not a folder: {root}")

    by_lang = defaultdict(list)
    docs, manifests, entries = [], [], []
    top_dirs = defaultdict(int)

    for dirpath, dirnames, filenames in os.walk(root):
        dirnames[:] = sorted(d for d in dirnames if d not in SKIP_DIRS and not d.startswith("."))
        rel_dir = os.path.relpath(dirpath, root)
        depth = 0 if rel_dir == "." else rel_dir.count(os.sep) + 1
        for name in sorted(filenames):
            full = os.path.join(dirpath, name)
            rel = os.path.relpath(full, root).replace(os.sep, "/")
            stem, ext = os.path.splitext(name)
            ext = ext.lower()
            if name in MANIFESTS:
                manifests.append(rel)
            if ext in DOC_EXT and (depth <= 1 or "doc" in rel.lower() or stem.upper() in {"README", "CLAUDE"}):
                if stem.lower() not in {"license", "requirements"}:
                    docs.append(rel)
            if ext in LANGS and not name.endswith((".min.js", ".min.css", ".d.ts")):
                lines = count_lines(full)
                by_lang[LANGS[ext]].append((rel, lines))
                top = rel.split("/")[0] if "/" in rel else "(root)"
                top_dirs[top] += 1
                if stem.lower() in ENTRY_NAMES and depth <= 3:
                    entries.append(rel)

    source = [f for files in by_lang.values() for f in files]
    n = len(source)
    total_lines = sum(l for _, l in source)
    t, advice = tier(n)

    print(f"PROJECT: {root}")
    print(f"SIZE TIER: {t}  ({n} source files, ~{total_lines} lines) -> {advice}\n")

    print("DOCS (read these first):")
    for d in docs[:40] or ["(none found)"]:
        print(f"  {d}")
    if len(docs) > 40:
        print(f"  ... and {len(docs) - 40} more")

    print("\nMANIFESTS / CONFIG (what it depends on and how it's built):")
    for m in manifests[:30] or ["(none found)"]:
        print(f"  {m}")

    print("\nLIKELY ENTRY POINTS (where the program starts):")
    for e in entries[:20] or ["(none obvious - look for setup()/loop(), main(), or the manifest's start script)"]:
        print(f"  {e}")

    print("\nSOURCE FILES PER TOP-LEVEL FOLDER:")
    for d, c in sorted(top_dirs.items(), key=lambda x: -x[1])[:25]:
        print(f"  {d:<30} {c}")

    print("\nLANGUAGES:")
    for lang, files in sorted(by_lang.items(), key=lambda x: -sum(l for _, l in x[1])):
        print(f"  {lang:<22} {len(files):>5} files  {sum(l for _, l in files):>8} lines")

    print("\nBIGGEST SOURCE FILES (often where the core logic lives):")
    for rel, lines in sorted(source, key=lambda x: -x[1])[:15]:
        print(f"  {lines:>6}  {rel}")


if __name__ == "__main__":
    main()
