import json
import unittest

from mean_var_std import calculate


class CalculateTest(unittest.TestCase):
    def setUp(self):
        self.result = calculate([0, 1, 2, 3, 4, 5, 6, 7, 8])

    def test_rejects_a_list_that_is_not_nine_long(self):
        with self.assertRaisesRegex(ValueError, "List must contain nine numbers."):
            calculate([1, 2, 3])
        with self.assertRaises(ValueError):
            calculate(list(range(10)))

    def test_all_six_keys_are_present(self):
        self.assertEqual(
            sorted(self.result),
            sorted(["mean", "variance", "standard deviation", "max", "min", "sum"]),
        )

    def test_mean_by_column_row_and_flat(self):
        self.assertEqual(self.result["mean"], [[3.0, 4.0, 5.0], [1.0, 4.0, 7.0], 4.0])

    def test_variance_by_column_row_and_flat(self):
        self.assertEqual(self.result["variance"], [[6.0, 6.0, 6.0], [0.6666666666666666] * 3, 6.666666666666667])

    def test_standard_deviation(self):
        self.assertEqual(
            self.result["standard deviation"],
            [[2.449489742783178] * 3, [0.816496580927726] * 3, 2.581988897471611],
        )

    def test_max_min_and_sum(self):
        self.assertEqual(self.result["max"], [[6.0, 7.0, 8.0], [2.0, 5.0, 8.0], 8.0])
        self.assertEqual(self.result["min"], [[0.0, 1.0, 2.0], [0.0, 3.0, 6.0], 0.0])
        self.assertEqual(self.result["sum"], [[9.0, 12.0, 15.0], [3.0, 12.0, 21.0], 36.0])

    def test_result_is_json_serialisable(self):
        self.assertIn('"mean"', json.dumps(self.result))

    def test_accepts_strings_of_numbers(self):
        self.assertEqual(calculate(["1"] * 9)["sum"][2], 9.0)

    def test_nested_shape_is_three_parts_each_with_three_entries(self):
        for key, value in self.result.items():
            self.assertEqual(len(value), 3, key)
            self.assertEqual(len(value[0]), 3, key)
            self.assertEqual(len(value[1]), 3, key)


if __name__ == "__main__":
    unittest.main()
