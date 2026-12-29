import unittest

from basics_exercises import introduction, order_total, split_minutes


class BasicsExerciseTests(unittest.TestCase):
    def test_introduction_trims_input(self):
        self.assertEqual(introduction(" Sam ", " Python "), "Sam is learning Python.")

    def test_introduction_rejects_blank_fields(self):
        with self.assertRaises(ValueError):
            introduction("", "Python")

    def test_order_total_normal_and_zero_quantity(self):
        self.assertAlmostEqual(order_total(2.5, 4), 10.0)
        self.assertEqual(order_total(9, 0), 0)

    def test_order_total_rejects_negative_values(self):
        with self.assertRaises(ValueError):
            order_total(-1, 1)
        with self.assertRaises(ValueError):
            order_total(1, -1)

    def test_minutes_conversion_and_boundary(self):
        self.assertEqual(split_minutes(135), (2, 15))
        self.assertEqual(split_minutes(0), (0, 0))
        with self.assertRaises(ValueError):
            split_minutes(-1)


if __name__ == "__main__":
    unittest.main()
