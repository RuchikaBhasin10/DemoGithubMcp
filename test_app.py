import unittest

from app import greet


class GreetTests(unittest.TestCase):
    def test_greet_uses_default_name(self):
        self.assertEqual(greet(), "Hello, world!")

    def test_greet_uses_provided_name(self):
        self.assertEqual(greet("Ada"), "Hello, Ada!")


if __name__ == "__main__":
    unittest.main()
