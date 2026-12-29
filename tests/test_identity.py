import unittest

from calc import identity


class IdentityTests(unittest.TestCase):
    def test_positive(self):
        self.assertEqual(identity(5), 5)

    def test_zero(self):
        self.assertEqual(identity(0), 0)

    def test_negative(self):
        self.assertEqual(identity(-7), -7)

    def test_large_integers(self):
        for n in (10**100, -(10**100)):
            with self.subTest(n=n):
                self.assertEqual(identity(n), n)


if __name__ == "__main__":
    unittest.main()
