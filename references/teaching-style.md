# Teaching style

How to write every explanation, in chat and in the document. The reader is smart but loses focus in dense, jargon-heavy text. The goal is that they never have to re-read a sentence to get it.

## Contents

1. Shape of the text
2. Words
3. Analogies
4. Code snippets
5. Honesty
6. Before / after examples

## 1. Shape of the text

- **One idea per paragraph**, 1-3 sentences. If a paragraph needs "also" or "additionally", split it.
- **Lead with the point.** First sentence says what this is for or what to remember. Details after.
- **Bold the one thing to remember** in each paragraph or section. Keep it rare (key words in tables and glossary terms are fine), or bold stops meaning anything.
- **Bullets and numbered steps** for anything that happens in order or is a list of parts.
- **Headings that are questions or plain labels**: "What does this file do?", "How a request gets answered". Not "Architectural Overview".
- **It reads like an explanation, not a form.** No quizzes, no question-and-answer blocks, no "check yourself", no "in this note" lists. Sections flow from one to the next like a friend explaining it in order.
- **Small diagrams** in plain text are welcome:

  ```
  Button click -> sends form -> server checks it -> saves to database -> shows "Done!"
  ```

## 2. Words

- Use the words you would use talking to a friend at a desk. "Starts", "sends", "saves", "checks", "waits for".
- A technical word is fine when the person will meet it again (in code, docs, errors). Explain it once, in one sentence, the first time, and add it to the "Words used" table at the end of the document:
  > **API** - a set of doors one program opens so other programs can ask it for things.
- Never use filler buzzwords: leverage, robust, seamless, scalable, powerful, cutting-edge, best-in-class, utilize, facilitate, paradigm, ecosystem (unless literal), synergy.
- Avoid stacked jargon ("an async event-driven middleware pipeline"). Unpack it into a sentence or two of plain steps.
- Numbers and names from the real project make things concrete: say `main.py`, `port 3000`, `every 50 ms`, not "the main module", "a port", "periodically".

## 3. Analogies

- **Use one only when it actually makes the idea easier.** If a plain sentence already explains it, skip the comparison. A forced analogy is worse than none; most sections won't need one.
- Good candidates are ideas that are abstract or invisible: how parts talk to each other, maths, timing, safety checks. Good sources: a restaurant (frontend = waiter, backend = kitchen, database = pantry), a post office, a recipe, a to-do list, a relay race.
- A **concrete example with real numbers** from the project is often better than an analogy: "if you click Pick at x = 200 mm, the arm first turns 14 degrees, then..." 
- Pick analogies from ordinary life, not other tech.
- If the analogy breaks in a way that matters, say so in one line: "Unlike a real waiter, this one can serve 1,000 tables at once."

## 4. Code snippets

- Short: usually 3-15 lines. Cut the rest with `...`.
- Always give the file path (and line numbers if handy) above the snippet.
- After the snippet, explain it in plain words, line by line if it is tricky, or as a numbered walk-through:
  1. Line 3 reads the temperature.
  2. Line 4 checks if it's too hot.
  3. If yes, line 5 turns the fan on.
- Do not paste whole files. The document points to the code; it doesn't replace it.

## 5. Honesty

- If you are inferring *why* something was done, say "probably" or "likely" and give the clue: "Probably split out so the tests can use it too - `tests/` imports it."
- If something looks unfinished, unused or confusing, say so plainly; that helps understanding too. Don't judge or suggest fixes unless asked.
- If you could not work something out by reading, say "I couldn't tell from the code how X happens" rather than invent it.

## 6. Before / after examples

**Too dense:**
> The application leverages a RESTful API layer built on Express middleware to facilitate CRUD operations against a MongoDB persistence layer.

**Better:**
> The server (`server.js`) is the project's **kitchen**: the web page sends it orders, and it does the work.
> - It uses **Express**, a library that makes it easy to say "when someone asks for `/notes`, run this function".
> - Notes are kept in **MongoDB**, a database - think of it as the pantry where everything is stored between visits.
> - There are four kinds of order: make a note, read notes, change a note, delete a note.

**Too abstract:**
> The state management solution ensures UI consistency.

**Better:**
> `store.js` keeps **one shared copy of the app's data** (like a whiteboard everyone in the office reads from). When it changes, every screen that shows that data redraws itself, so two screens never disagree.
