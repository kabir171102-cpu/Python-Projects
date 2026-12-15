import unittest

from typing_master.passage_library import PASSAGES, PracticePassage


class PassageLibraryTests(unittest.TestCase):
    def test_library_has_fifty_original_passages(self) -> None:
        self.assertEqual(len(PASSAGES), 50)
        self.assertTrue(all(isinstance(item, PracticePassage) for item in PASSAGES))

    def test_titles_and_passage_texts_are_unique(self) -> None:
        titles = [item.title.casefold() for item in PASSAGES]
        texts = [" ".join(item.text.casefold().split()) for item in PASSAGES]

        self.assertEqual(len(set(titles)), len(PASSAGES))
        self.assertEqual(len(set(texts)), len(PASSAGES))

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
