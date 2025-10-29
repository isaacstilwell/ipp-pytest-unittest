from UTCalc import NaturalLanguageCalculator
import unittest

class TestOperations(unittest.TestCase):
    def setUp(self):
        self.calc = NaturalLanguageCalculator()

    def tearDown(self):
        self.calc = None

    def test_one_plus_one(self):
        res = self.calc.solve_equation("one plus one")
        self.assertEqual(res, 2)

    def test_ten_minus_five(self):
        res = self.calc.solve_equation("ten minus five")
        self.assertEqual(res, 5)

    def test_one_divided_by_three(self):
        res = self.calc.solve_equation("one divided by three")
        self.assertAlmostEqual(res, 0.333, 3)

    def test_zero(self):
        with self.assertRaises(ValueError):
            self.calc.solve_equation("zero plus two")

