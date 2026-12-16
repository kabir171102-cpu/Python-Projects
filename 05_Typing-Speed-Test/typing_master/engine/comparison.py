"""Character-level comparison for final typed text."""

from array import array
from dataclasses import dataclass


_STOP = 0
_MATCH = 1
_SUBSTITUTE = 2
_DELETE_REFERENCE = 3
_INSERT_TYPED = 4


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


@dataclass(frozen=True)
class LiveAlignmentResult:
    """Character alignment and reference position for the current input."""

    reference_cursor: int
    correct_reference_indices: tuple[int, ...]
    incorrect_reference_indices: tuple[int, ...]
    correct_typed_indices: tuple[int, ...]
    incorrect_typed_indices: tuple[int, ...]
    ambiguous: bool


class LiveTextAlignment:
    """Incrementally align typed text to prefixes of a reference passage.

    Each edit-distance path starts at both string beginnings. Among equally
    good reference prefixes, it chooses the one closest in length to the typed
    prefix, then the earliest prefix. Each new typed character extends the
    previous prefix frontier: it may match or substitute at the next expected
    position, remain an insertion against already-consumed text, or advance
    farther when the edit-distance path supports skipped reference text.
    Backtracking ties prefer a match, substitution, reference deletion, then
    typed insertion. Rebuilding the frontier from current text makes forward
    typing stable while allowing edits and caret moves to map backward.
    """

    def __init__(self, reference: str) -> None:
        self.reference = reference
        self._typed = ""
        self._last_update_key: tuple[str, int] | None = None
        self._last_result: LiveAlignmentResult | None = None
        self._distance_rows = [
            array("I", range(len(reference) + 1))
        ]
        self._prefix_cursors = [0]
        self._prefix_ambiguities = [False]
        self._directions = [
            bytearray(
                [_STOP] + [_DELETE_REFERENCE] * len(reference)
            )
        ]

    def update(
        self,
        typed: str,
        typed_cursor: int | None = None,
    ) -> LiveAlignmentResult:
        """Return the alignment at the insertion caret and for all typed text."""
        if typed_cursor is None:
            typed_cursor = len(typed)
        if not 0 <= typed_cursor <= len(typed):
            raise ValueError("typed_cursor must be within the typed text")

        update_key = (typed, typed_cursor)
        if update_key == self._last_update_key:
            if self._last_result is None:
                raise RuntimeError("Cached alignment result is missing")
            return self._last_result

        self._update_rows(typed)
        reference_cursor, ambiguous = self._reference_position(typed_cursor)
        (
            correct_reference,
            incorrect_reference,
            correct_typed,
            incorrect_typed,
        ) = self._character_statuses(len(typed))
        result = LiveAlignmentResult(
            reference_cursor=reference_cursor,
            correct_reference_indices=tuple(correct_reference),
            incorrect_reference_indices=tuple(incorrect_reference),
            correct_typed_indices=tuple(correct_typed),
            incorrect_typed_indices=tuple(incorrect_typed),
            ambiguous=ambiguous,
        )
        self._last_update_key = update_key
        self._last_result = result
        return result

    def _update_rows(self, typed: str) -> None:
        if typed.startswith(self._typed):
            shared_prefix = len(self._typed)
        else:
            shared_prefix = 0
            shared_limit = min(len(self._typed), len(typed))
            while (
                shared_prefix < shared_limit
                and self._typed[shared_prefix] == typed[shared_prefix]
            ):
                shared_prefix += 1

        del self._distance_rows[shared_prefix + 1 :]
        del self._prefix_cursors[shared_prefix + 1 :]
        del self._prefix_ambiguities[shared_prefix + 1 :]
        del self._directions[shared_prefix + 1 :]

        for typed_index in range(shared_prefix, len(typed)):
            previous = self._distance_rows[-1]
            row = array("I", [typed_index + 1]) + array(
                "I",
                [0] * len(self.reference),
            )
            directions = bytearray(len(self.reference) + 1)
            directions[0] = _INSERT_TYPED

            for reference_index, reference_character in enumerate(
                self.reference,
                start=1,
            ):
                if typed[typed_index] == reference_character:
                    candidates = (
                        (previous[reference_index - 1], _MATCH),
                        (row[reference_index - 1] + 1, _DELETE_REFERENCE),
                        (previous[reference_index] + 1, _INSERT_TYPED),
                    )
                else:
                    candidates = (
                        (
                            previous[reference_index - 1] + 1,
                            _SUBSTITUTE,
                        ),
                        (row[reference_index - 1] + 1, _DELETE_REFERENCE),
                        (previous[reference_index] + 1, _INSERT_TYPED),
                    )
                row[reference_index], directions[reference_index] = min(
                    candidates,
                    key=lambda candidate: (candidate[0], candidate[1]),
                )

            self._distance_rows.append(row)
            endpoint, ambiguous = self._select_reference_position(
                row,
                typed_index + 1,
            )
            previous_cursor = self._prefix_cursors[-1]
            if endpoint > previous_cursor:
                cursor = endpoint
            elif (
                previous_cursor < len(self.reference)
                and typed[typed_index] == self.reference[previous_cursor]
            ):
                cursor = previous_cursor + 1
            elif typed[typed_index] in self.reference[:previous_cursor]:
                cursor = previous_cursor
            else:
                cursor = min(previous_cursor + 1, len(self.reference))
            self._prefix_cursors.append(cursor)
            self._prefix_ambiguities.append(ambiguous)
            self._directions.append(directions)

        self._typed = typed

    def _reference_position(self, typed_cursor: int) -> tuple[int, bool]:
        return (
            self._prefix_cursors[typed_cursor],
            self._prefix_ambiguities[typed_cursor],
        )

    @staticmethod
    def _select_reference_position(
        row: array,
        typed_prefix_length: int,
    ) -> tuple[int, bool]:
        minimum_distance = min(row)
        candidates = [
            reference_index
            for reference_index, distance in enumerate(row)
            if distance == minimum_distance
        ]
        closest_distance = min(
            abs(reference_index - typed_prefix_length)
            for reference_index in candidates
        )
        closest_candidates = [
            reference_index
            for reference_index in candidates
            if (
                abs(reference_index - typed_prefix_length)
                == closest_distance
            )
        ]
        return min(closest_candidates), len(closest_candidates) > 1

    def _character_statuses(
        self,
        typed_length: int,
    ) -> tuple[list[int], list[int], list[int], list[int]]:
        reference_endpoint, _ = self._reference_position(typed_length)
        correct_reference = []
        incorrect_reference = []
        correct_typed = []
        incorrect_typed = []

        typed_index = typed_length
        reference_index = reference_endpoint
        while typed_index > 0 or reference_index > 0:
            direction = self._directions[typed_index][reference_index]
            if direction == _MATCH:
                correct_typed.append(typed_index - 1)
                correct_reference.append(reference_index - 1)
                typed_index -= 1
                reference_index -= 1
            elif direction == _SUBSTITUTE:
                incorrect_typed.append(typed_index - 1)
                incorrect_reference.append(reference_index - 1)
                typed_index -= 1
                reference_index -= 1
            elif direction == _DELETE_REFERENCE:
                incorrect_reference.append(reference_index - 1)
                reference_index -= 1
            elif direction == _INSERT_TYPED:
                incorrect_typed.append(typed_index - 1)
                typed_index -= 1
            else:
                raise RuntimeError("Alignment path contains an invalid step")

        correct_reference.reverse()
        incorrect_reference.reverse()
        correct_typed.reverse()
        incorrect_typed.reverse()

        return (
            correct_reference,
            incorrect_reference,
            correct_typed,
            incorrect_typed,
        )
