# Diagnostic

The goal is to find out what you actually know, not to get a good score.
A wrong answer or "no idea" tells me as much as a right one.

## Rules
- **No AI, no Google, no docs.** Turn off Copilot or any AI autocomplete in your editor while you do this.
- If you don't know something, write `don't know`. If you half-know it, write what you think and say how confident you are.
- Use your own words. Rough notes are fine.

## Part 1: Knowledge check (`part1_questions.md`)
Write your answers under each question in that file.

## Part 2: Bug hunt (`part2_bughunt/`)
`results.py` is a small results aggregator, the kind of thing your framework might have.
It has a docstring spec and **several bugs**.

1. Read the spec and the code.
2. Create `part2_bughunt/test_results.py` and write pytest tests that **fail because of the bugs**. Write the tests first and don't fix anything yet.
3. Run them with `python3 -m pytest part2_bughunt -v` from the repo root.
4. Then fix `results.py` until every test passes.
5. Bonus: if pytest prints any warnings, explain what they mean and how you'd make them go away.

Commit when you're done with each part. Practising small, clear commits counts too.
