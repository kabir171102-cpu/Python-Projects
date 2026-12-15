import unittest

from typing_master.engine.comparison import compare_text


class CompareTextTests(unittest.TestCase):
    def test_exact_matching_text(self) -> None:
        result = compare_text("The cat.", "The cat.")

        self.assertEqual(result.correct_characters, 8)
        self.assertEqual(result.substitutions, 0)
        self.assertEqual(result.insertions, 0)
        self.assertEqual(result.deletions, 0)
        self.assertEqual(result.total_errors, 0)

    def test_both_texts_empty(self) -> None:
        result = compare_text("", "")

        self.assertEqual(result.correct_characters, 0)
        self.assertEqual(result.total_errors, 0)

    def test_empty_typed_text_counts_missing_characters(self) -> None:
        result = compare_text("cat", "")

        self.assertEqual(result.correct_characters, 0)
        self.assertEqual(result.deletions, 3)
        self.assertEqual(result.total_errors, 3)

    def test_empty_reference_counts_extra_characters(self) -> None:
        result = compare_text("", "cat")

        self.assertEqual(result.correct_characters, 0)
        self.assertEqual(result.insertions, 3)
        self.assertEqual(result.total_errors, 3)

    def test_character_substitution(self) -> None:
        result = compare_text("cat", "cut")

        self.assertEqual(result.correct_characters, 2)
        self.assertEqual(result.substitutions, 1)
        self.assertEqual(result.total_errors, 1)

    def test_extra_character_is_an_insertion(self) -> None:
        result = compare_text("cat", "cats")

        self.assertEqual(result.correct_characters, 3)
        self.assertEqual(result.insertions, 1)
        self.assertEqual(result.total_errors, 1)

    def test_missing_character_is_a_deletion(self) -> None:
        result = compare_text("cats", "cat")

        self.assertEqual(result.correct_characters, 3)
        self.assertEqual(result.deletions, 1)
        self.assertEqual(result.total_errors, 1)

    def test_multiple_errors_are_counted(self) -> None:
        result = compare_text("abcde", "axcde!")

        self.assertEqual(result.correct_characters, 4)
        self.assertEqual(result.substitutions, 1)
        self.assertEqual(result.insertions, 1)
        self.assertEqual(result.deletions, 0)
        self.assertEqual(result.total_errors, 2)

    def test_comparison_is_case_sensitive(self) -> None:
        result = compare_text("AbC", "abc")

        self.assertEqual(result.correct_characters, 1)
        self.assertEqual(result.substitutions, 2)

    def test_punctuation_is_compared_exactly(self) -> None:
        result = compare_text("hello!", "hello?")

        self.assertEqual(result.correct_characters, 5)
        self.assertEqual(result.substitutions, 1)

    def test_whitespace_is_compared_exactly(self) -> None:
        result = compare_text("a b", "ab")

        self.assertEqual(result.correct_characters, 2)
        self.assertEqual(result.deletions, 1)

    def test_insertions_and_deletions_preserve_matching_characters(self) -> None:
        insertion = compare_text("ac", "abc")
        deletion = compare_text("abc", "ac")

        self.assertEqual(insertion.correct_characters, 2)
        self.assertEqual(insertion.insertions, 1)
        self.assertEqual(deletion.correct_characters, 2)
        self.assertEqual(deletion.deletions, 1)

    def test_repeated_characters_have_deterministic_counts(self) -> None:
        first_result = compare_text("aab", "ab")
        second_result = compare_text("aab", "ab")

        self.assertEqual(first_result.correct_characters, 2)
        self.assertEqual(first_result.deletions, 1)
        self.assertEqual(first_result, second_result)

    def test_substitutions_win_ties_against_insert_delete_pair(self) -> None:
        result = compare_text("ab", "ba")

        self.assertEqual(result.substitutions, 2)
        self.assertEqual(result.insertions, 0)
        self.assertEqual(result.deletions, 0)


if __name__ == "__main__":
    unittest.main()
