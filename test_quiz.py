import io
import unittest
from contextlib import redirect_stderr, redirect_stdout
from unittest.mock import patch

import quiz


class QuizTests(unittest.TestCase):
    def run_game(self, args, replies):
        output = io.StringIO()
        with redirect_stdout(output), patch("builtins.input", side_effect=replies):
            quiz.main(args)
        return output.getvalue()

    def test_bank(self):
        self.assertEqual(len({q.code for q in quiz.QUESTIONS}), len(quiz.QUESTIONS))
        expected = ["14", "3", "yth", "True", "[2, 4, 6]", "-3", "ziuq",
                    "1", "go", "False", "2", "3"]
        self.assertEqual(len(quiz.QUESTIONS), len(expected))
        for q, answer in zip(quiz.QUESTIONS, expected):
            self.assertEqual(len(q.choices), 4)
            self.assertEqual(len(set(q.choices)), 4)
            self.assertEqual(q.choices["ABCD".index(q.key)], answer)

    def test_perfect(self):
        self.assertIn("Final score: 12/12", self.run_game([], list("BDACBCBADBCD")))

    def test_invalid_and_lowercase(self):
        text = self.run_game(["--count", "1"], ["", "AB", " b "])
        self.assertEqual(text.count("Enter one letter"), 2)
        self.assertIn("Final score: 1/1", text)

    def test_topic(self):
        text = self.run_game(["--topic", "strings"], list("ABA"))
        self.assertIn("Final score: 3/3", text)
        self.assertNotIn("17 // 5", text)

    def test_retry_only_mistakes(self):
        text = self.run_game(["--count", "2", "--retry"], list("BAD"))
        self.assertIn("Final score: 1/2", text)
        self.assertIn("Final score: 1/1", text)
        self.assertEqual(text.count("17 // 5"), 2)
        self.assertEqual(text.count("2 + 3 * 4"), 1)

    def test_no_retry_when_correct(self):
        self.assertNotIn("Retry round", self.run_game(["--count", "1", "--retry"], ["B"]))

    def test_bad_count(self):
        for value in ("0", "-1", "4"):
            with redirect_stderr(io.StringIO()), self.assertRaises(SystemExit) as error:
                quiz.main(["--topic", "lists", "--count", value])
            self.assertEqual(error.exception.code, 2)

    def test_shuffle_before_limit(self):
        with patch("quiz.random.shuffle", side_effect=lambda items: items.reverse()):
            text = self.run_game(["--shuffle", "--count", "1"], ["D"])
        self.assertIn("Final score: 1/1", text)


if __name__ == "__main__":
    unittest.main()
