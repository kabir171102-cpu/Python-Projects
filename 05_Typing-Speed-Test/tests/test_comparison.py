import unittest
from unittest.mock import patch

from typing_master.engine.comparison import (
    LiveTextAlignment,
    compare_text,
)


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


class LiveTextAlignmentTests(unittest.TestCase):
    def test_exact_typing_advances_to_the_reference_end(self) -> None:
        result = LiveTextAlignment("Hello, world!").update("Hello, world!")

        self.assertEqual(result.reference_cursor, len("Hello, world!"))
        self.assertEqual(result.correct_reference_indices, tuple(range(13)))
        self.assertEqual(result.incorrect_reference_indices, ())
        self.assertFalse(result.ambiguous)

    def test_substitutions_advance_the_cursor_and_are_highlighted(self) -> None:
        result = LiveTextAlignment("cat").update("cut")

        self.assertEqual(result.reference_cursor, 3)
        self.assertEqual(result.correct_reference_indices, (0, 2))
        self.assertEqual(result.incorrect_reference_indices, (1,))
        self.assertEqual(result.incorrect_typed_indices, (1,))

    def test_insertions_do_not_consume_a_reference_character(self) -> None:
        result = LiveTextAlignment("abc").update("aXbc")

        self.assertEqual(result.reference_cursor, 3)
        self.assertEqual(result.incorrect_reference_indices, ())
        self.assertEqual(result.incorrect_typed_indices, (1,))

    def test_missing_characters_are_marked_when_later_text_matches(self) -> None:
        result = LiveTextAlignment("abcd").update("acd")

        self.assertEqual(result.reference_cursor, 4)
        self.assertEqual(result.incorrect_reference_indices, (1,))
        self.assertEqual(result.incorrect_typed_indices, ())

    def test_skipped_words_realign_when_later_sequence_supports_the_skip(
        self,
    ) -> None:
        reference = "the quick fox jumps over the fence"
        typed = "the fox jumps over the fence"
        result = LiveTextAlignment(reference).update(typed)

        self.assertEqual(result.reference_cursor, len(reference))
        self.assertTrue(result.incorrect_reference_indices)
        self.assertEqual(result.incorrect_typed_indices, ())
        self.assertFalse(result.ambiguous)

    def test_repeated_characters_and_words_use_stable_earliest_alignment(
        self,
    ) -> None:
        repeated_character = LiveTextAlignment("ababa")
        repeated_word = LiveTextAlignment("go go now")

        first_character_result = repeated_character.update("aba")
        second_character_result = repeated_character.update("aba")
        repeated_word_result = repeated_word.update("go")

        self.assertEqual(first_character_result.reference_cursor, 3)
        self.assertEqual(second_character_result, first_character_result)
        self.assertEqual(repeated_word_result.reference_cursor, 2)

    def test_equal_lengths_do_not_imply_the_reference_cursor_is_at_end(self) -> None:
        reference = "abca"
        typed = "aabc"
        result = LiveTextAlignment(reference).update(typed)

        self.assertEqual(len(typed), len(reference))
        self.assertEqual(result.reference_cursor, 3)
        self.assertFalse(result.ambiguous)

    def test_cursor_tracks_the_typed_insertion_position(self) -> None:
        alignment = LiveTextAlignment("abcde")
        result = alignment.update("abXde", typed_cursor=3)

        self.assertEqual(result.reference_cursor, 3)
        self.assertEqual(result.incorrect_typed_indices, (2,))

    def test_rapid_forward_typing_keeps_the_prefix_frontier_stable(self) -> None:
        alignment = LiveTextAlignment("abcdef")
        positions = []

        for typed in ("b", "bx", "bxa"):
            result = alignment.update(typed)
            positions.append(result.reference_cursor)

        self.assertEqual(positions, [1, 2, 2])
        self.assertEqual(positions, sorted(positions))

    def test_repeated_characters_and_words_do_not_oscillate(self) -> None:
        cases = (
            ("ababa", ("a", "ab", "aba", "abab", "ababa")),
            (
                "go go now",
                ("g", "go", "go ", "go g", "go go", "go go "),
            ),
        )
        for reference, prefixes in cases:
            with self.subTest(reference=reference):
                alignment = LiveTextAlignment(reference)
                positions = [
                    alignment.update(typed).reference_cursor
                    for typed in prefixes
                ]
                self.assertEqual(positions, sorted(positions))

    def test_wrong_character_followed_by_correct_input_stays_stable(self) -> None:
        alignment = LiveTextAlignment("abcdef")
        positions = [
            alignment.update(typed).reference_cursor
            for typed in ("b", "bx", "bxa")
        ]

        self.assertEqual(positions, [1, 2, 2])

    def test_backspace_and_caret_movement_recompute_the_frontier(self) -> None:
        alignment = LiveTextAlignment("abcdef")
        self.assertEqual(alignment.update("bxa").reference_cursor, 2)
        self.assertEqual(alignment.update("bx").reference_cursor, 2)
        self.assertEqual(alignment.update("b").reference_cursor, 1)

        typed = "abcdef"
        self.assertEqual(
            alignment.update(typed, typed_cursor=6).reference_cursor,
            6,
        )
        self.assertEqual(
            alignment.update(typed, typed_cursor=3).reference_cursor,
            3,
        )
        self.assertEqual(
            alignment.update(typed, typed_cursor=6).reference_cursor,
            6,
        )

    def test_same_text_and_caret_are_deterministic_after_other_updates(
        self,
    ) -> None:
        alignment = LiveTextAlignment("abcdef")
        expected = LiveTextAlignment("abcdef").update("bxa", typed_cursor=3)

        alignment.update("abc", typed_cursor=3)
        alignment.update("ax", typed_cursor=2)
        actual = alignment.update("bxa", typed_cursor=3)

        self.assertEqual(actual, expected)

    def test_identical_text_and_caret_reuse_the_cached_result(self) -> None:
        alignment = LiveTextAlignment("abcdef")
        expected = alignment.update("abc", typed_cursor=3)

        with patch.object(alignment, "_update_rows") as update_rows:
            actual = alignment.update("abc", typed_cursor=3)

        self.assertIs(actual, expected)
        update_rows.assert_not_called()

    def test_edits_recompute_alignment_after_backspace(self) -> None:
        alignment = LiveTextAlignment("abcd")
        alignment.update("abX")

        result = alignment.update("ab")

        self.assertEqual(result.reference_cursor, 2)
        self.assertEqual(result.incorrect_reference_indices, ())
        self.assertEqual(result.incorrect_typed_indices, ())


if __name__ == "__main__":
    unittest.main()
