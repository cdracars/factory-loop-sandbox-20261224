import unittest

from calc import absolute


class AbsoluteTests(unittest.TestCase):
    def test_negative(self):
        for n in (-1, -7, -(10**100)):
            with self.subTest(n=n):
                self.assertEqual(absolute(n), -n)

    def test_zero(self):
        self.assertEqual(absolute(0), 0)

    def test_positive(self):
        for n in (1, 5, 10**100):
            with self.subTest(n=n):
                self.assertEqual(absolute(n), n)


if __name__ == "__main__":
    unittest.main()
