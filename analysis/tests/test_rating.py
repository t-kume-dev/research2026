import unittest

from emgpipe.__main__ import parse_rating


class ParseRatingTest(unittest.TestCase):
    def test_ok(self):
        self.assertEqual(parse_rating(" 7 "), 7)
        self.assertEqual(parse_rating("１０"), 10)

    def test_blank_skips(self):
        self.assertIsNone(parse_rating(""))

    def test_bad(self):
        for t in ["0", "11", "abc", "3.5"]:
            with self.assertRaises(ValueError):
                parse_rating(t)


if __name__ == "__main__":
    unittest.main()
