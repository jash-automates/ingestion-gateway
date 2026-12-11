# Work log

## Session: replay protection (Cycle 5)
- Built: a freshness check so old copied requests are refused, and tests for each door.
- What broke: a misplaced if, a comma inside abs(), and a test that passed for the wrong reason.
- What I learned: a test is only worth keeping if it fails when the code it checks is broken.
GitHub: pushed the project and wrote a README.
## Cycle 6: Milestone 2, Door D (sqlite notebook)

What I built: a notebook (notebook.py) that remembers each seal, and Door D in webhook_app.py that refuses a copy with status 409.

What broke: SQLite gave a ProgrammingError because the key was made in one thread and used in another. Fixed with check_same_thread=False.

What I learned: Door D protects the system from duplicate requests by remembering every seal it has already served.

Known weakness: tests share tickets.db and pass because the clock moves. Next: give each test its own empty notebook.

## Cycle 7: Milestone 2 closed, test isolation

What I built: a pytest fixture that gives every test its own fresh notebook, and uses monkeypatch to swap the name conn inside webhook_app.

What I learned: a test that passes only because the clock moves is not safe, so every test needs its own fresh notebook.

Result: the duplicate test passes with the same letter as another test, so the suite no longer depends on the clock.