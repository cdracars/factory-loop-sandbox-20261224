import unittest

from calc import triple


class TripleTests(unittest.TestCase):
    def test_positive(self):
        self.assertEqual(triple(3), 9)

    def test_zero(self):
        self.assertEqual(triple(0), 0)

    def test_negative(self):
        self.assertEqual(triple(-3), -9)


if __name__ == "__main__":
    unittest.main()
