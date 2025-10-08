import unittest
from calculator import Calculator


class TestCalculator(unittest.TestCase):
    def setUp(self):
        self.calc = Calculator()

    def test_add(self):
        self.assertEqual(self.calc.add(2, 3), 5)
        self.assertEqual(self.calc.add(-1, 1), 0)
        self.assertEqual(self.calc.add(0, 0), 0)
        self.assertEqual(self.calc.add(2.5, 3.5), 6.0)

    def test_subtract(self):
        self.assertEqual(self.calc.subtract(5, 3), 2)
        self.assertEqual(self.calc.subtract(1, 1), 0)
        self.assertEqual(self.calc.subtract(-1, -1), 0)
        self.assertEqual(self.calc.subtract(10.5, 2.5), 8.0)

    def test_multiply(self):
        self.assertEqual(self.calc.multiply(3, 4), 12)
        self.assertEqual(self.calc.multiply(0, 5), 0)
        self.assertEqual(self.calc.multiply(-2, 3), -6)
        self.assertEqual(self.calc.multiply(2.5, 4), 10.0)

    def test_divide(self):
        self.assertEqual(self.calc.divide(10, 2), 5)
        self.assertEqual(self.calc.divide(9, 3), 3)
        self.assertEqual(self.calc.divide(-6, 2), -3)
        self.assertEqual(self.calc.divide(7.5, 2.5), 3.0)

    def test_divide_by_zero(self):
        with self.assertRaises(ValueError) as context:
            self.calc.divide(10, 0)
        self.assertEqual(str(context.exception), "Cannot divide by zero")

    def test_invalid_input_types(self):
        with self.assertRaises(TypeError) as context:
            self.calc.add("5", 3)
        self.assertEqual(str(context.exception), "Both arguments must be numbers")

        with self.assertRaises(TypeError) as context:
            self.calc.subtract(5, "3")
        self.assertEqual(str(context.exception), "Both arguments must be numbers")

        with self.assertRaises(TypeError) as context:
            self.calc.multiply(None, 5)
        self.assertEqual(str(context.exception), "Both arguments must be numbers")

        with self.assertRaises(TypeError) as context:
            self.calc.divide([], 2)
        self.assertEqual(str(context.exception), "Both arguments must be numbers")

    def test_edge_cases(self):
        self.assertEqual(self.calc.add(float('inf'), 1), float('inf'))
        self.assertTrue(self.calc.add(float('nan'), 1) != self.calc.add(float('nan'), 1))


if __name__ == '__main__':
    unittest.main()