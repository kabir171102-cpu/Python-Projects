import math
import unittest

from typing_master.engine.metrics import calculate_metrics


class CalculateMetricsTests(unittest.TestCase):
    def test_raw_wpm_uses_total_typed_characters(self) -> None:
        result = calculate_metrics("abcdefghij", "abcdefghij", 60)

        self.assertEqual(result.raw_wpm, 2.0)

    def test_net_wpm_uses_correct_characters(self) -> None:
        result = calculate_metrics("abcdefghij", "abcxefghij", 60)

        self.assertEqual(result.net_wpm, 1.8)

    def test_accuracy_uses_the_longer_text_as_denominator(self) -> None:
        result = calculate_metrics("abcd", "abxd", 60)

        self.assertEqual(result.accuracy, 75.0)

    def test_missing_characters_reduce_accuracy(self) -> None:
        result = calculate_metrics("abcd", "acd", 60)

        self.assertEqual(result.correct_characters, 3)
        self.assertEqual(result.deletions, 1)
        self.assertEqual(result.accuracy, 75.0)

    def test_both_texts_empty_have_zero_accuracy(self) -> None:
        result = calculate_metrics("", "", 60)

        self.assertEqual(result.accuracy, 0.0)

    def test_empty_reference_with_typed_text_has_zero_accuracy(self) -> None:
        result = calculate_metrics("", "abc", 60)

        self.assertEqual(result.accuracy, 0.0)
        self.assertEqual(result.insertions, 3)

    def test_empty_input_has_zero_accuracy_and_speed(self) -> None:
        result = calculate_metrics("abc", "", 60)

        self.assertEqual(result.raw_wpm, 0.0)
        self.assertEqual(result.net_wpm, 0.0)
        self.assertEqual(result.accuracy, 0.0)
        self.assertEqual(result.total_typed_characters, 0)
        self.assertEqual(result.deletions, 3)

    def test_completely_incorrect_input_has_zero_net_speed(self) -> None:
        result = calculate_metrics("abc", "xyz", 60)

        self.assertEqual(result.raw_wpm, 0.6)
        self.assertEqual(result.net_wpm, 0.0)
        self.assertEqual(result.accuracy, 0.0)
        self.assertEqual(result.substitutions, 3)
        self.assertEqual(result.total_errors, 3)

    def test_extra_characters_affect_raw_speed_and_accuracy(self) -> None:
        result = calculate_metrics("abc", "abcz", 60)

        self.assertEqual(result.raw_wpm, 0.8)
        self.assertEqual(result.net_wpm, 0.6)
        self.assertEqual(result.accuracy, 75.0)
        self.assertEqual(result.insertions, 1)

    def test_missing_characters_count_as_deletions(self) -> None:
        result = calculate_metrics("abcd", "acd", 60)

        self.assertEqual(result.correct_characters, 3)
        self.assertEqual(result.deletions, 1)
        self.assertEqual(result.total_errors, 1)

    def test_mixed_correct_substituted_and_extra_text(self) -> None:
        result = calculate_metrics("abcd", "axcde", 60)

        self.assertEqual(result.correct_characters, 3)
        self.assertEqual(result.substitutions, 1)
        self.assertEqual(result.insertions, 1)
        self.assertEqual(result.deletions, 0)
        self.assertEqual(result.total_errors, 2)
        self.assertEqual(result.accuracy, 60.0)

    def test_zero_elapsed_time_returns_zero_speeds(self) -> None:
        result = calculate_metrics("abcde", "abcde", 0)

        self.assertEqual(result.raw_wpm, 0.0)
        self.assertEqual(result.net_wpm, 0.0)
        self.assertEqual(result.accuracy, 100.0)

    def test_positive_subsecond_time_uses_actual_duration(self) -> None:
        result = calculate_metrics("abcde", "abcde", 0.5)

        self.assertEqual(result.raw_wpm, 120.0)
        self.assertEqual(result.net_wpm, 120.0)

    def test_negative_elapsed_time_is_rejected(self) -> None:
        with self.assertRaisesRegex(ValueError, "cannot be negative"):
            calculate_metrics("a", "a", -0.1)

    def test_non_finite_elapsed_times_are_rejected(self) -> None:
        for elapsed_seconds in (math.nan, math.inf, -math.inf):
            with self.subTest(elapsed_seconds=elapsed_seconds):
                with self.assertRaisesRegex(ValueError, "must be finite"):
                    calculate_metrics("a", "a", elapsed_seconds)


if __name__ == "__main__":
    unittest.main()
