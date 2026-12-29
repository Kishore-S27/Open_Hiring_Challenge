import unittest

from conditional_loops import (
    classify_triangle,
    count_even,
    factorial,
    multiplication_table,
    ticket_price,
)


class Challenge39ConditionalLoopTests(unittest.TestCase):
    def test_ticket_price_age_boundaries_and_invalid_input(self):
        self.assertEqual(ticket_price(0), 0)
        self.assertEqual(ticket_price(5), 5)
        self.assertEqual(ticket_price(18), 10)
        with self.assertRaises(ValueError):
            ticket_price(-1)

    def test_triangle_types_and_invalid_sides(self):
        self.assertEqual(classify_triangle(3, 3, 3), "equilateral")
        self.assertEqual(classify_triangle(3, 3, 4), "isosceles")
        self.assertEqual(classify_triangle(3, 4, 5), "scalene")
        self.assertEqual(classify_triangle(1, 2, 3), "invalid")
        self.assertEqual(classify_triangle(0, 2, 2), "invalid")

    def test_count_even_including_empty_input(self):
        self.assertEqual(count_even([2, 3, 4]), 2)
        self.assertEqual(count_even([]), 0)

    def test_table_contains_ten_multiples(self):
        self.assertEqual(multiplication_table(3), [3, 6, 9, 12, 15, 18, 21, 24, 27, 30])
        self.assertEqual(multiplication_table(0), [0] * 10)

    def test_factorial_boundary_and_invalid_input(self):
        self.assertEqual(factorial(5), 120)
        self.assertEqual(factorial(0), 1)
        with self.assertRaises(ValueError):
            factorial(-1)


if __name__ == "__main__":
    unittest.main()
