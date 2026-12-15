"""Compatibility access to the first passage in the practice library."""

from .passage_library import PASSAGES


PRACTICE_PASSAGE = PASSAGES[0].text

__all__ = ["PRACTICE_PASSAGE"]
