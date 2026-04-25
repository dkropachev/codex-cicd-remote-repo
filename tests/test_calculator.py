import unittest

from app.calculator import multiply


class CalculatorTests(unittest.TestCase):
    def test_multiplies_numbers(self):
        self.assertEqual(multiply(3, 4), 12)


if __name__ == "__main__":
    unittest.main()
