# Contributing to Python Quick Quiz

## Report a problem

Open an issue with your Python version, operating system, command, inputs and expected output. Remove personal paths and secrets. For an incorrect answer, include the expression and explain the Python rule involved.

## Suggest a question

Choose a short, deterministic Python expression. Provide four distinct choices, the correct letter and a one-sentence explanation. Avoid network calls, file access and version-dependent output.

## Send a change

1. Fork the repository and create a branch for one change.
2. Add a regression test in `test_quiz.py` for a bug fix. For a new question, update the expected outputs, perfect-round answers, relevant topic tests and README counts.
3. Run `python3 -m unittest -v` or `py -m unittest -v` on Windows.
4. Try a short round with `--count 2 --retry` and deliberately miss one question.
5. Open a pull request describing what changed and how you tested it.

Keep the quiz runnable with the Python standard library. Contributions are distributed under the [MIT License](LICENSE).
