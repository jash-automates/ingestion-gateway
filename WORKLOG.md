# Work log

## Session: replay protection (Cycle 5)
- Built: a freshness check so old copied requests are refused, and tests for each door.
- What broke: a misplaced if, a comma inside abs(), and a test that passed for the wrong reason.
- What I learned: a test is only worth keeping if it fails when the code it checks is broken.
GitHub: pushed the project and wrote a README.