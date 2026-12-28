import unittest

from calc import absolute


class AbsoluteTests(unittest.TestCase):
    def test_positive(self):
        self.assertEqual(absolute(5), 5)

    def test_zero(self):
        self.assertEqual(absolute(0), 0)

    def test_negative(self):
        self.assertEqual(absolute(-7), 7)


if __name__ == "__main__":
    unittest.main()
