"""Predict Python output in a terminal. Run python quiz.py --help."""
import argparse
import random
from typing import NamedTuple


class Question(NamedTuple):
    topic: str
    code: str
    choices: tuple
    key: str
    why: str


QUESTIONS = (
    Question("numbers", "2 + 3 * 4", ("20", "14", "24", "18"), "B",
             "Multiplication happens before addition."),
    Question("numbers", "17 // 5", ("3.4", "2", "4", "3"), "D",
             "Floor division rounds the quotient down."),
    Question("strings", '"Python"[1:4]', ("yth", "Pyt", "ytho", "tho"), "A",
             "Index 1 is included and index 4 is excluded."),
    Question("logic", 'bool("False")', ("False", "None", "True", "TypeError"), "C",
             "Every non-empty string is truthy."),
    Question("lists", "list(range(2, 8, 2))",
             ("[2, 4, 6, 8]", "[2, 4, 6]", "[4, 6]", "[2, 8]"), "B",
             "Start at 2 and step by 2. The stop value 8 is excluded."),
    Question("numbers", "-7 // 3", ("-2", "2", "-3", "-1"), "C",
             "Floor division rounds toward negative infinity."),
    Question("strings", '"quiz"[::-1]', ("quiz", "ziuq", "ziu", "iuq"), "B",
             "A step of -1 reads the string backwards."),
    Question("strings", '"banana".count("ana")', ("1", "2", "0", "3"), "A",
             "The two occurrences overlap. count only takes non-overlapping matches."),
    Question("logic", '0 or "go"', ("True", "False", "0", "go"), "D",
             "Zero is falsy, so or returns the second operand."),
    Question("logic", "1 < 2 < 2", ("True", "False", "2", "1"), "B",
             "Both comparisons must hold. 2 is not less than 2."),
    Question("lists", "[1, 2, 3][-2]", ("1", "3", "2", "IndexError"), "C",
             "The last item is at -1. The previous one is at -2."),
    Question("lists", "len([[1, 2], [], [3]])", ("6", "4", "2", "3"), "D",
             "The outer list contains three items, including the empty list."),
)


def play(questions):
    missed = []
    for number, q in enumerate(questions, 1):
        print(f"\n{number}/{len(questions)}  print({q.code})")
        choices = dict(zip("ABCD", q.choices))
        for letter, answer in choices.items():
            print(f"  {letter}) {answer}")
        while True:
            guess = input("Your answer (A-D): ").strip().upper()
            if guess in choices:
                break
            print("Enter one letter from A to D.")
        if guess == q.key:
            print("Correct!")
        else:
            missed.append(q)
            print(f"Correct answer: {q.key}) {choices[q.key]}")
        print(q.why)
    print(f"\nFinal score: {len(questions) - len(missed)}/{len(questions)}")
    return missed


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--topic", choices=sorted({q.topic for q in QUESTIONS}))
    parser.add_argument("--count", type=int, help="Number of questions to play")
    parser.add_argument("--shuffle", action="store_true", help="Shuffle before selection")
    parser.add_argument("--retry", action="store_true", help="Replay mistakes once")
    args = parser.parse_args(argv)
    pool = [q for q in QUESTIONS if not args.topic or q.topic == args.topic]
    if args.count is not None and not 1 <= args.count <= len(pool):
        parser.error(f"--count must be between 1 and {len(pool)} for this selection")
    if args.shuffle:
        random.shuffle(pool)
    print("Python Quick Quiz | Predict the output")
    missed = play(pool[:args.count])
    if args.retry and missed:
        print("Retry round")
        play(missed)


if __name__ == "__main__":
    try:
        main()
    except (EOFError, KeyboardInterrupt):
        print("\nQuiz ended.")
