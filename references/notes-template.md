# Notes templates

Templates for the files in `Learn/`. Replace everything in `<angle brackets>`. Drop a section only if it truly has nothing in it; keep the order.

## Contents

1. `00-start-here.md`
2. `NN-<topic>.md`
3. `glossary.md`

---

## 1. `Learn/00-start-here.md`

```markdown
# <Project name> - start here

> Notes written <date> to help you understand this project. Size: <small/medium/large> (<N> source files), so these notes cover <everything / the main topics>.

## What is this, in 3 lines

1. **What it does:** <one plain sentence>
2. **Who/what uses it:** <a person in a browser, a robot arm, another program...>
3. **Built with:** <main language + 1-3 key tools, each with a 3-word plain meaning>

## The big picture

<A small text diagram showing the main parts and how things flow between them.>

```
<User> -> <part A> -> <part B> -> <result>
```

<2-4 bullets: each main part, what it's for, and its folder/file.>

## What happens when it runs

<Numbered steps of one typical run, from start (power on / open the page / run the command) to the end result. Name the file for each step.>

## Where things live

| Folder / file | What's in it |
|---|---|
| `<path>` | <plain description> |

<Only the folders that matter. Skip dependencies and generated files.>

## Reading order

1. [<Topic 1>](01-<topic>.md) - <one line: what you'll understand after>
2. ...
- [Glossary](glossary.md) - every technical word, in plain English

## Other parts, briefly

<Medium/large projects only: one line each for parts not covered in depth. Say they were left out on purpose.>

## The short version

<2-3 lines: the one thing to remember about how this project works.>

## Questions I asked

<Empty at first. Follow-up questions and their answers get added here.>
```

---

## 2. `Learn/NN-<topic>.md`

```markdown
# <NN>. <Topic name in plain words, e.g. "How a message gets sent">

In this note:
- <what you'll learn 1>
- <what you'll learn 2>

## What is it for?

**<One sentence. The single most important thing about this part.>**

## Think of it like...

<One everyday analogy, 2-4 lines. Where it breaks, if that matters.>

## How it works, step by step

1. <step> (`<file>`)
2. <step>
3. ...

## The real code

`<path/to/file>` (lines <a>-<b>):

```<lang>
<3-15 lines>
```

<Plain walk-through of what those lines do.>

<Repeat for at most 2-3 snippets.>

## How it connects

- **Gets <what> from:** <other part / file>
- **Hands <what> to:** <other part / file>

## Why was it built this way?

<What choice was made, what the alternative would have been, and the likely reason. Mark guesses ("probably") and give the clue you saw.>

## Watch out for

<Optional: confusing names, surprising behaviour, unfinished bits. Facts only, no fixes unless asked.>

## Check yourself

1. <question that tests the main idea>
2. <question that connects it to another part>

<details><summary>Answers</summary>

1. <answer>
2. <answer>

</details>

## The short version

<1-2 lines.>
```

---

## 3. `Learn/glossary.md`

```markdown
# Glossary

Every technical word used in these notes, A to Z. One plain line each, plus where you'll see it in this project.

| Word | Plain meaning | In this project |
|---|---|---|
| **<term>** | <one simple sentence> | <file or topic note where it shows up> |
```
