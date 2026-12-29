import unittest

from conditional_loops import classify_number, count_vowels, fizzbuzz, grade_from_score, sum_to_n


class ConditionalLoopTests(unittest.TestCase):
    def test_classify_positive_negative_and_zero(self):
        self.assertEqual(classify_number(4), "positive")
        self.assertEqual(classify_number(-1), "negative")
        self.assertEqual(classify_number(0), "zero")

    def test_grade_boundaries_and_invalid_score(self):
        self.assertEqual(grade_from_score(90), "A")
        self.assertEqual(grade_from_score(60), "D")
        self.assertEqual(grade_from_score(0), "F")
        with self.assertRaises(ValueError):
            grade_from_score(101)

    def test_sum_loop_including_zero(self):
        self.assertEqual(sum_to_n(5), 15)
        self.assertEqual(sum_to_n(0), 0)
        with self.assertRaises(ValueError):
            sum_to_n(-1)

    def test_vowel_count_case_and_empty_input(self):
        self.assertEqual(count_vowels("Data"), 2)
        self.assertEqual(count_vowels(""), 0)

    def test_fizzbuzz_values_and_lower_boundary(self):
        self.assertEqual(fizzbuzz(5), ["1", "2", "Fizz", "4", "Buzz"])
        self.assertEqual(fizzbuzz(15)[-1], "FizzBuzz")
        with self.assertRaises(ValueError):
            fizzbuzz(0)


if __name__ == "__main__":
    unittest.main()
