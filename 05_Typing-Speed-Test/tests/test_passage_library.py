import unittest

from typing_master.passage_library import (
    PASSAGES,
    PASSAGE_CATEGORIES,
    PracticePassage,
    get_passages_by_category,
)


class PassageLibraryTests(unittest.TestCase):
    def test_library_has_exactly_two_hundred_passages(self) -> None:
        self.assertEqual(len(PASSAGES), 200)
        self.assertTrue(all(isinstance(item, PracticePassage) for item in PASSAGES))

    def test_titles_are_unique_and_passage_texts_are_distinct(self) -> None:
        titles = [item.title.casefold() for item in PASSAGES]
        texts = [" ".join(item.text.casefold().split()) for item in PASSAGES]

        self.assertEqual(len(set(titles)), len(PASSAGES))
        self.assertEqual(len(set(texts)), len(PASSAGES))

    def test_every_category_contains_exactly_fifty_passages(self) -> None:
        self.assertEqual(
            {passage.category for passage in PASSAGES},
            set(PASSAGE_CATEGORIES),
        )
        self.assertTrue(
            all(passage.category in PASSAGE_CATEGORIES for passage in PASSAGES)
        )
        for category in PASSAGE_CATEGORIES:
            with self.subTest(category=category):
                self.assertEqual(len(get_passages_by_category(category)), 50)

    def test_filtering_returns_only_the_requested_category(self) -> None:
        for category in PASSAGE_CATEGORIES:
            with self.subTest(category=category):
                filtered = get_passages_by_category(category)
                self.assertEqual(len(filtered), 50)
                self.assertTrue(
                    all(passage.category == category for passage in filtered)
                )

    def test_added_passages_meet_the_word_count_target(self) -> None:
        for passage in PASSAGES[50:]:
            with self.subTest(title=passage.title):
                self.assertGreaterEqual(len(passage.text.split()), 100)
                self.assertLessEqual(len(passage.text.split()), 180)

    def test_passages_are_not_near_duplicates(self) -> None:
        from difflib import SequenceMatcher

        normalized_texts = [
            " ".join(item.text.casefold().split())
            for item in PASSAGES
        ]
        for index, text in enumerate(normalized_texts):
            for other_text in normalized_texts[index + 1 :]:
                self.assertLess(
                    SequenceMatcher(None, text, other_text).ratio(),
                    0.8,
                )


if __name__ == "__main__":
    unittest.main()
