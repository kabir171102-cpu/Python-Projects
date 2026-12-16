import unittest

from typing_master.passage_library import (
    PASSAGES,
    PASSAGE_CATEGORIES,
    PracticePassage,
    get_passages_by_category,
)


class PassageLibraryTests(unittest.TestCase):
    def test_library_has_fifty_original_passages(self) -> None:
        self.assertEqual(len(PASSAGES), 50)
        self.assertTrue(all(isinstance(item, PracticePassage) for item in PASSAGES))

    def test_titles_and_passage_texts_are_unique(self) -> None:
        titles = [item.title.casefold() for item in PASSAGES]
        texts = [" ".join(item.text.casefold().split()) for item in PASSAGES]

        self.assertEqual(len(set(titles)), len(PASSAGES))
        self.assertEqual(len(set(texts)), len(PASSAGES))

    def test_every_passage_has_a_valid_category_and_all_categories_are_used(self) -> None:
        self.assertEqual(
            {passage.category for passage in PASSAGES},
            set(PASSAGE_CATEGORIES),
        )
        self.assertTrue(
            all(passage.category in PASSAGE_CATEGORIES for passage in PASSAGES)
        )
        for category in PASSAGE_CATEGORIES:
            with self.subTest(category=category):
                self.assertTrue(get_passages_by_category(category))

    def test_filtering_returns_only_the_requested_category(self) -> None:
        for category in PASSAGE_CATEGORIES:
            with self.subTest(category=category):
                filtered = get_passages_by_category(category)
                self.assertTrue(filtered)
                self.assertTrue(
                    all(passage.category == category for passage in filtered)
                )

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
