import unittest

from typing_master.engine import (
    SessionState,
    TypingSession,
    calculate_metrics,
)


class ControlledClock:
    def __init__(self) -> None:
        self.current_time = 100.0

    def __call__(self) -> float:
        return self.current_time

    def advance(self, seconds: float) -> None:
        self.current_time += seconds


class TypingSessionTests(unittest.TestCase):
    def setUp(self) -> None:
        self.clock = ControlledClock()
        self.session = TypingSession(10, clock=self.clock)

    def test_new_session_is_idle_with_full_time_remaining(self) -> None:
        self.assertIs(self.session.state, SessionState.IDLE)
        self.assertEqual(self.session.elapsed_seconds, 0.0)
        self.assertEqual(self.session.remaining_seconds, 10.0)

    def test_start_begins_timing(self) -> None:
        self.session.start()
        self.clock.advance(2.5)

        self.assertIs(self.session.state, SessionState.RUNNING)
        self.assertEqual(self.session.elapsed_seconds, 2.5)
        self.assertEqual(self.session.remaining_seconds, 7.5)

    def test_restart_resets_elapsed_and_remaining_time(self) -> None:
        self.session.start()
        self.clock.advance(4.0)
        self.session.restart()
        self.clock.advance(1.25)

        self.assertIs(self.session.state, SessionState.RUNNING)
        self.assertEqual(self.session.elapsed_seconds, 1.25)
        self.assertEqual(self.session.remaining_seconds, 8.75)

    def test_restart_after_completion_starts_a_fresh_run(self) -> None:
        self.session.start()
        self.clock.advance(3.0)
        self.session.finish()
        self.session.restart()

        self.assertIs(self.session.state, SessionState.RUNNING)
        self.assertEqual(self.session.elapsed_seconds, 0.0)
        self.assertEqual(self.session.remaining_seconds, 10.0)

    def test_explicit_finish_freezes_elapsed_time(self) -> None:
        self.session.start()
        self.clock.advance(3.0)
        self.session.finish()
        self.clock.advance(2.0)

        self.assertIs(self.session.state, SessionState.COMPLETED)
        self.assertEqual(self.session.elapsed_seconds, 3.0)
        self.assertEqual(self.session.remaining_seconds, 0.0)

    def test_session_remains_running_just_before_expiration(self) -> None:
        self.session.start()
        self.clock.advance(9.999)

        self.assertIs(self.session.state, SessionState.RUNNING)
        self.assertAlmostEqual(self.session.remaining_seconds, 0.001)
        self.assertAlmostEqual(self.session.elapsed_seconds, 9.999)

    def test_session_completes_at_exact_expiration_boundary(self) -> None:
        self.session.start()
        self.clock.advance(10.0)

        self.assertIs(self.session.state, SessionState.COMPLETED)
        self.assertEqual(self.session.elapsed_seconds, 10.0)
        self.assertEqual(self.session.remaining_seconds, 0.0)

    def test_session_completes_after_expiration(self) -> None:
        self.session.start()
        self.clock.advance(12.0)

        self.assertIs(self.session.state, SessionState.COMPLETED)
        self.assertEqual(self.session.elapsed_seconds, 10.0)
        self.assertEqual(self.session.remaining_seconds, 0.0)

    def test_explicit_finish_after_expiration_records_duration(self) -> None:
        self.session.start()
        self.clock.advance(12.0)

        self.session.finish()

        self.assertIs(self.session.state, SessionState.COMPLETED)
        self.assertEqual(self.session.elapsed_seconds, 10.0)
        self.assertEqual(self.session.remaining_seconds, 0.0)

    def test_completed_session_stays_completed(self) -> None:
        self.session.start()
        self.clock.advance(10.0)
        self.assertIs(self.session.state, SessionState.COMPLETED)
        self.clock.advance(5.0)

        self.assertIs(self.session.state, SessionState.COMPLETED)
        self.assertEqual(self.session.elapsed_seconds, 10.0)
        self.assertEqual(self.session.remaining_seconds, 0.0)
        with self.assertRaisesRegex(RuntimeError, "only an idle session"):
            self.session.start()
        with self.assertRaisesRegex(RuntimeError, "only a running session"):
            self.session.finish()

    def test_elapsed_time_can_be_passed_to_metrics(self) -> None:
        session = TypingSession(60, clock=self.clock)
        session.start()
        self.clock.advance(60.0)

        metrics = calculate_metrics("abcde", "abcde", session.elapsed_seconds)

        self.assertEqual(metrics.raw_wpm, 1.0)
        self.assertEqual(metrics.net_wpm, 1.0)

    def test_start_is_rejected_when_session_is_not_idle(self) -> None:
        self.session.start()
        with self.assertRaisesRegex(RuntimeError, "only an idle session"):
            self.session.start()

        self.clock.advance(1.0)
        self.session.finish()
        with self.assertRaisesRegex(RuntimeError, "only an idle session"):
            self.session.start()

    def test_finish_is_rejected_before_start(self) -> None:
        with self.assertRaisesRegex(RuntimeError, "only a running session"):
            self.session.finish()

    def test_duration_must_be_finite_and_positive(self) -> None:
        for duration in (
            0,
            -1,
            float("nan"),
            float("inf"),
            float("-inf"),
            None,
            "10",
            True,
            10**400,
        ):
            with self.subTest(duration=duration):
                with self.assertRaisesRegex(ValueError, "finite and positive"):
                    TypingSession(duration)

    def test_non_callable_clock_is_rejected(self) -> None:
        with self.assertRaisesRegex(TypeError, "clock must be callable"):
            TypingSession(10, clock=100)

    def test_invalid_clock_readings_are_rejected(self) -> None:
        invalid_readings = (
            True,
            "101.0",
            float("nan"),
            float("inf"),
            float("-inf"),
        )
        for reading in invalid_readings:
            with self.subTest(reading=reading):
                clock = ControlledClock()
                session = TypingSession(10, clock=clock)
                session.start()
                clock.current_time = reading

                with self.assertRaisesRegex(RuntimeError, "clock must return"):
                    _ = session.elapsed_seconds

                clock.current_time = 100.0
                self.assertEqual(session.elapsed_seconds, 0.0)
                self.assertEqual(session.remaining_seconds, 10.0)

    def test_backward_clock_readings_are_rejected_without_changing_session(self) -> None:
        self.session.start()
        self.clock.advance(2.0)
        self.assertEqual(self.session.elapsed_seconds, 2.0)
        self.clock.current_time = 101.0

        with self.assertRaisesRegex(RuntimeError, "never move backwards"):
            _ = self.session.elapsed_seconds
        with self.assertRaisesRegex(RuntimeError, "never move backwards"):
            _ = self.session.remaining_seconds
        with self.assertRaisesRegex(RuntimeError, "never move backwards"):
            self.session.finish()

        self.clock.current_time = 102.0
        self.assertIs(self.session.state, SessionState.RUNNING)
        self.assertEqual(self.session.elapsed_seconds, 2.0)
        self.assertEqual(self.session.remaining_seconds, 8.0)
        self.session.finish()
        self.assertEqual(self.session.elapsed_seconds, 2.0)


if __name__ == "__main__":
    unittest.main()
