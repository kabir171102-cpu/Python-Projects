"""Character-level comparison for final typed text."""

from dataclasses import dataclass


@dataclass(frozen=True)
class ComparisonResult:
    """Counts from an optimal alignment of a reference and typed text."""

    correct_characters: int
    substitutions: int
    insertions: int
    deletions: int

    @property
    def total_errors(self) -> int:
        """Return final uncorrected errors in the typed text and omissions."""
        return self.substitutions + self.insertions + self.deletions


def compare_text(reference: str, typed: str) -> ComparisonResult:
    """Compare two strings using Levenshtein-style dynamic programming.

    The alignment minimizes edit operations, where a substitution, insertion,
    or deletion each costs one and an exact character match costs zero.
    During backtracking, ties are resolved in this order: exact match,
    substitution, deletion, then insertion. This makes the operation counts
    deterministic, including when repeated characters admit multiple optimal
    alignments. Comparisons are exact: case, spaces, and punctuation matter.
    """
    reference_length = len(reference)
    typed_length = len(typed)

    distances = [
        [0] * (typed_length + 1)
        for _ in range(reference_length + 1)
    ]

    for reference_index in range(reference_length + 1):
        distances[reference_index][0] = reference_index
    for typed_index in range(typed_length + 1):
        distances[0][typed_index] = typed_index

    for reference_index in range(1, reference_length + 1):
        for typed_index in range(1, typed_length + 1):
            substitution_cost = (
                0
                if reference[reference_index - 1] == typed[typed_index - 1]
                else 1
            )
            distances[reference_index][typed_index] = min(
                distances[reference_index - 1][typed_index - 1]
                + substitution_cost,
                distances[reference_index - 1][typed_index] + 1,
                distances[reference_index][typed_index - 1] + 1,
            )

    correct_characters = 0
    substitutions = 0
    insertions = 0
    deletions = 0
    reference_index = reference_length
    typed_index = typed_length

    while reference_index > 0 or typed_index > 0:
        current_distance = distances[reference_index][typed_index]

        if (
            reference_index > 0
            and typed_index > 0
            and reference[reference_index - 1] == typed[typed_index - 1]
            and current_distance
            == distances[reference_index - 1][typed_index - 1]
        ):
            correct_characters += 1
            reference_index -= 1
            typed_index -= 1
        elif (
            reference_index > 0
            and typed_index > 0
            and current_distance
            == distances[reference_index - 1][typed_index - 1] + 1
        ):
            substitutions += 1
            reference_index -= 1
            typed_index -= 1
        elif (
            reference_index > 0
            and current_distance
            == distances[reference_index - 1][typed_index] + 1
        ):
            deletions += 1
            reference_index -= 1
        else:
            insertions += 1
            typed_index -= 1

    return ComparisonResult(
        correct_characters=correct_characters,
        substitutions=substitutions,
        insertions=insertions,
        deletions=deletions,
    )
