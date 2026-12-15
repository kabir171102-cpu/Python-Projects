"""Typing speed and accuracy calculations."""

import math
from dataclasses import dataclass

from .comparison import compare_text


@dataclass(frozen=True)
class MetricsResult:
    """Typing metrics calculated from the final text and elapsed time."""

    raw_wpm: float
    net_wpm: float
    accuracy: float
    correct_characters: int
    total_typed_characters: int
    substitutions: int
    insertions: int
    deletions: int
    total_errors: int


def calculate_metrics(
    reference: str,
    typed: str,
    elapsed_seconds: float,
) -> MetricsResult:
    """Calculate character-based typing metrics.

    A zero elapsed time produces zero WPM while still returning text-based
    counts and accuracy. Negative or non-finite elapsed times are invalid.
    Callers that measure elapsed time should use a monotonic clock.
    """
    if not math.isfinite(elapsed_seconds):
        raise ValueError("elapsed_seconds must be finite.")
    if elapsed_seconds < 0:
        raise ValueError("elapsed_seconds cannot be negative.")

    comparison = compare_text(reference, typed)
    total_typed_characters = len(typed)

    if elapsed_seconds == 0:
        raw_wpm = 0.0
        net_wpm = 0.0
    else:
        elapsed_minutes = elapsed_seconds / 60
        raw_wpm = total_typed_characters / 5 / elapsed_minutes
        net_wpm = comparison.correct_characters / 5 / elapsed_minutes

    maximum_characters = max(len(reference), total_typed_characters)
    accuracy = (
        comparison.correct_characters / maximum_characters * 100
        if maximum_characters
        else 0.0
    )

    return MetricsResult(
        raw_wpm=raw_wpm,
        net_wpm=net_wpm,
        accuracy=accuracy,
        correct_characters=comparison.correct_characters,
        total_typed_characters=total_typed_characters,
        substitutions=comparison.substitutions,
        insertions=comparison.insertions,
        deletions=comparison.deletions,
        total_errors=comparison.total_errors,
    )
