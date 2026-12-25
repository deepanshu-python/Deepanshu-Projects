# Python Quick Quiz

**12 questions · 4 topics · No external dependencies**

Predict what Python prints, check the explanation, then replay the questions you missed. Everything runs in your terminal. Scores stay in the current session.

[Quiz source](quiz.py) · [Contribute](CONTRIBUTING.md) · [MIT license](LICENSE)

## Try one

```python
print("banana".count("ana"))
```

**A** 1　 **B** 2　 **C** 0　 **D** 3

<details>
<summary>Reveal the answer</summary>

**A · 1**. The matches share the middle “a”. Python counts non-overlapping matches, so the second one does not count.

</details>

## Play in a minute

Download [quiz.py](quiz.py) using GitHub's **Download raw file** button. Open a terminal in that folder with Python 3.8 or later installed.

| Platform | Start a short round |
| --- | --- |
| Windows | `py quiz.py --shuffle --count 5 --retry` |
| macOS or Linux | `python3 quiz.py --shuffle --count 5 --retry` |

Enter **A**, **B**, **C** or **D** and press Enter. Lowercase works. Each correct answer earns one point. The retry round has its own score. Press Ctrl+C to quit.

## Choose a practice session

Use `py` in place of `python3` on Windows.

| Goal | Command |
| --- | --- |
| All 12 questions in order | `python3 quiz.py` |
| String slicing and counting | `python3 quiz.py --topic strings` |
| Arithmetic and floor division | `python3 quiz.py --topic numbers` |
| Truth values and comparisons | `python3 quiz.py --topic logic` |
| List indexing and ranges | `python3 quiz.py --topic lists` |
| Two random questions on lists | `python3 quiz.py --topic lists --shuffle --count 2` |

Each topic has three questions. Use `--retry` with any session to repeat missed questions once. Run `python3 quiz.py --help` for all options.

## Check the project

With both Python files in the same folder, run `python3 -m unittest -v`. The [tests](test_quiz.py) cover scoring, answer validation, topic filtering, shuffled selection and retry behavior.
