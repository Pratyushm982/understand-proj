# Document template

The shape of the single explainer document. Write it as a markdown draft; `scripts/make_pdf.py` turns it into the PDF. Use only headings, paragraphs, lists, tables, quotes, code blocks, bold and italics (no raw HTML or images). Replace everything in `<angle brackets>`. It should read top to bottom like one long, friendly explanation, not a form: write proper sentences between headings, and leave out any section that has nothing useful in it.

```markdown
# <Project name>, explained

<One short paragraph: what the project does, who or what uses it, and what it's built with (each key tool with a few plain words on what it's for). Someone who reads only this paragraph should know what the project is.>

> Written <date>. This project is <small/medium/large> (<N> files of its own code), so this explains <every part / the main parts>.

## The big picture

<Two or three sentences on how the project is organised: the main parts and what each is for.>

```
<A small text diagram of the main parts and how things flow between them.>
```

<The one key idea that makes the design click, if there is one, in bold.>

## What happens when you run it

<A numbered walk-through of one typical use, from start (open the app / power on / run the command) to the end result. Name the file for each step. Use a concrete example with real values where you can: "you click Pick on the red box at (200, 50)...".>

## <Part 1, named after what it does, e.g. "How the arm works out its angles">

<What this part is for, in one or two sentences. Lead with it.>

<If, and only if, it helps: an everyday comparison, 2-4 lines.>

<How it works, as plain paragraphs or numbered steps.>

`<path/to/file>` (lines <a>-<b>):

```<lang>
<3-15 real lines>
```

<What those lines do, in plain words, step by step if tricky.>

<Why it was probably built this way: the choice made, the alternative, and the clue you saw. Mark guesses as guesses.>

## <Part 2 ...>

<Same shape. Not every part needs code, a comparison or a "why"; include what helps understanding.>

## How it all fits together

<A short recap tying the parts back to the big picture: follow the example from "What happens when you run it" through the parts just explained.>

## Other parts, briefly

<Medium/large projects: one line each for parts not explained above (tests, helper scripts, copied reference code...). Say they were left out on purpose.>

## Worth knowing

<Facts that would surprise someone: unfinished parts, things only tested in simulation, confusing names. No fixes unless asked. Leave out if nothing.>

## Words used

| Word | Plain meaning |
|---|---|
| **<term>** | <one simple sentence> |
```
