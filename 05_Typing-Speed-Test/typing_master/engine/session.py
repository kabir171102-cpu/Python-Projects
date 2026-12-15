"""Headless lifecycle and timing for a single typing-test session."""

import math
import time
from enum import Enum
from typing import Callable


class SessionState(Enum):
    """Lifecycle states for a typing session."""

    IDLE = "idle"
    RUNNING = "running"
    COMPLETED = "completed"


class TypingSession:
    """Track one timed session using a monotonic clock.

    Expiration is observed when state, elapsed time, or remaining time is
    queried. This keeps the model headless and avoids background callbacks.
    An injected clock must return finite int or float values (not booleans)
    and must never move backwards.
    """

    def __init__(
        self,
        duration_seconds: float,
        clock: Callable[[], float] | None = None,
    ) -> None:
        self._duration_seconds = self._validate_duration(duration_seconds)
        if clock is not None and not callable(clock):
            raise TypeError("clock must be callable.")
        self._clock = clock if clock is not None else time.monotonic
        self._state = SessionState.IDLE
        self._started_at = 0.0
        self._elapsed_at_completion = 0.0
        self._last_clock_reading: float | None = None

    @staticmethod
    def _validate_duration(duration_seconds: float) -> float:
        if isinstance(duration_seconds, bool) or not isinstance(
            duration_seconds, (int, float)
        ):
            raise ValueError("duration_seconds must be finite and positive.")
        try:
            duration = float(duration_seconds)
        except OverflowError as error:
            raise ValueError(
                "duration_seconds must be finite and positive."
            ) from error
        if not math.isfinite(duration) or duration <= 0:
            raise ValueError("duration_seconds must be finite and positive.")
        return duration

    def _now(self) -> float:
        reading = self._clock()
        if isinstance(reading, bool) or not isinstance(reading, (int, float)):
            raise RuntimeError(
                "clock must return finite int or float values and never move backwards."
            )
        try:
            now = float(reading)
        except OverflowError as error:
            raise RuntimeError(
                "clock must return finite int or float values and never move backwards."
            ) from error
        if not math.isfinite(now):
            raise RuntimeError(
                "clock must return finite int or float values and never move backwards."
            )
        if (
            self._last_clock_reading is not None
            and now < self._last_clock_reading
        ):
            raise RuntimeError(
                "clock must return finite int or float values and never move backwards."
            )
        self._last_clock_reading = now
        return now

    def _start_at(self, now: float) -> None:
        self._started_at = now
        self._elapsed_at_completion = 0.0
        self._state = SessionState.RUNNING

    def _complete(self, elapsed_seconds: float) -> None:
        self._elapsed_at_completion = elapsed_seconds
        self._state = SessionState.COMPLETED

    @property
    def duration_seconds(self) -> float:
        """Return the configured session duration."""
        return self._duration_seconds

    @property
    def state(self) -> SessionState:
        """Return the current state, completing the session if expired."""
        if self._state is SessionState.RUNNING:
            now = self._now()
            if now >= self._started_at + self._duration_seconds:
                self._complete(self._duration_seconds)
        return self._state

    @property
    def elapsed_seconds(self) -> float:
        """Return elapsed time, capped and frozen once the session completes."""
        if self._state is SessionState.IDLE:
            return 0.0
        if self._state is SessionState.COMPLETED:
            return self._elapsed_at_completion

        now = self._now()
        elapsed = now - self._started_at
        if elapsed >= self._duration_seconds:
            self._complete(self._duration_seconds)
            return self._duration_seconds
        return elapsed

    @property
    def remaining_seconds(self) -> float:
        """Return time remaining, or zero once the session is completed."""
        if self._state is SessionState.IDLE:
            return self._duration_seconds
        if self._state is SessionState.COMPLETED:
            return 0.0

        remaining = self._started_at + self._duration_seconds - self._now()
        if remaining <= 0:
            self._complete(self._duration_seconds)
            return 0.0
        return remaining

    def start(self) -> None:
        """Start an idle session; use restart to begin another run."""
        if self._state is not SessionState.IDLE:
            raise RuntimeError("only an idle session can be started.")
        self._start_at(self._now())

    def restart(self) -> None:
        """Start a fresh run, resetting timing from any current state."""
        self._start_at(self._now())

    def finish(self) -> None:
        """Explicitly complete a running session and freeze its elapsed time."""
        if self._state is not SessionState.RUNNING:
            raise RuntimeError("only a running session can be finished.")

        elapsed = self._now() - self._started_at
        self._complete(min(elapsed, self._duration_seconds))
