import unittest

from python_basics import make_profile


class ProfileTests(unittest.TestCase):
    def test_valid_profile_formats_converted_values(self):
        self.assertEqual(
            make_profile("  Asha ", 19, 87.25),
            "Asha is 19 years old; average mark: 87.2%.",
        )

    def test_zero_age_and_boundary_mark_are_valid(self):
        self.assertEqual(make_profile("New learner", 0, 100), "New learner is 0 years old; average mark: 100.0%.")

    def test_empty_name_is_rejected(self):
        with self.assertRaisesRegex(ValueError, "name"):
            make_profile("  ", 18, 75)

    def test_negative_age_is_rejected(self):
        with self.assertRaisesRegex(ValueError, "age"):
            make_profile("Asha", -1, 75)

    def test_mark_outside_range_is_rejected(self):
        with self.assertRaisesRegex(ValueError, "average mark"):
            make_profile("Asha", 18, 100.1)


if __name__ == "__main__":
    unittest.main()
