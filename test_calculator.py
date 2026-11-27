import unittest

from calculator import add, divide

class CalculatorTests(unittest.TestCase):
    def test_adds_integers(self):
        self.assertEqual(add(2,3),5)

    def test_adds_floats(self):
        self.assertAlmostEqual(add(1.25,2.5),3.75)

    def test_divides_numbers(self):
        self.assertEqual(divide(8,2),4)

    def test_divide_by_zero_raises_value_error(self):
        with self.assertRaisesRegex(ValueError,"divisor must not be zero"):
            divide(1, 0)

if __name__ == "__main__":
    unittest.main()
