import tkinter as tk
import unittest
from unittest.mock import patch

from typing_master.engine import (
    SessionState,
    TypingSession,
    calculate_metrics,
)
from typing_master.engine.comparison import LiveTextAlignment
from typing_master.passage_library import (
    PASSAGE_CATEGORIES,
    get_passages_by_category,
)
from typing_master.passages import PRACTICE_PASSAGE
from typing_master.ui.main_window import TypingMasterApp
from typing_master.ui.styles import (
    COLOR_CORRECT,
    COLOR_CURRENT_CHARACTER,
    COLOR_INCORRECT,
)


class ControlledClock:
    def __init__(self) -> None:
        self.current_time = 0.0

    def __call__(self) -> float:
        return self.current_time

    def advance(self, seconds: float) -> None:
        self.current_time += seconds


class CountdownDisplayTests(unittest.TestCase):
    def test_formats_remaining_time_as_minutes_and_seconds(self) -> None:
        cases = (
            (0, "00:00"),
            (15, "00:15"),
            (59, "00:59"),
            (60, "01:00"),
            (120, "02:00"),
        )
        for remaining_seconds, expected in cases:
            with self.subTest(remaining_seconds=remaining_seconds):
                self.assertEqual(
                    TypingMasterApp._format_time(remaining_seconds),
                    expected,
                )

    def test_rounds_up_partial_seconds_without_showing_negative_time(self) -> None:
        self.assertEqual(TypingMasterApp._format_time(0.1), "00:01")
        self.assertEqual(TypingMasterApp._format_time(-0.1), "00:00")


class TypingMasterAppTests(unittest.TestCase):
    def setUp(self) -> None:
        try:
            self.root = tk.Tk()
        except tk.TclError as error:
            self.skipTest("Tk display is unavailable: {}".format(error))
        self.app = TypingMasterApp(self.root)
        self.root.update()

    def tearDown(self) -> None:
        if hasattr(self, "app") and not self.app._closed:
            self.app._on_close()

    def _select_short_session(self) -> ControlledClock:
        self.app.duration.set("15")
        self.app.duration_box.event_generate("<<ComboboxSelected>>")
        self.root.update()
        self.app.typing_area.focus_force()
        self.root.update()
        clock = ControlledClock()
        self.app.session = TypingSession(1, clock=clock)
        return clock

    def _type_key(self, keysym: str) -> None:
        self.app.typing_area.event_generate("<KeyPress>", keysym=keysym)
        self.app.typing_area.event_generate("<KeyRelease>", keysym=keysym)
        self.root.update()

    def _expire_short_session(self, clock: ControlledClock) -> None:
        self.root.after(50, clock.advance, 1.0)
        self.root.after(1200, self.root.quit)
        self.root.mainloop()
        self.root.update()

    def _set_clipboard_text(self, text: str) -> None:
        self.root.clipboard_clear()
        self.root.clipboard_append(text)
        self.root.update()

    def _set_test_passage(self, text: str) -> None:
        self.app.passage_text = text
        self.app._alignment_tracker = LiveTextAlignment(text)
        self.app._reference_cursor_position = 0
        self.app._last_alignment_snapshot = None
        self.app._last_alignment_result = None
        self.app.passage_display.configure(state="normal")
        self.app.passage_display.delete("1.0", "end")
        self.app.passage_display.insert("1.0", text)
        self.app.passage_display.configure(state="disabled")

    def test_duration_options_default_and_session_initialization(self) -> None:
        expected_durations = ("15", "30", "60", "120", "180", "240", "300")
        self.assertEqual(self.app.duration_box.cget("values"), expected_durations)
        self.assertEqual(self.app.duration.get(), "60")
        self.assertEqual(self.app.time_display.get(), "01:00")
        self.assertEqual(self.app.session.duration_seconds, 60)

        for duration in expected_durations:
            with self.subTest(duration=duration):
                self.app.duration.set(duration)
                self.app.duration_box.event_generate("<<ComboboxSelected>>")
                self.root.update()
                seconds = int(duration)
                self.assertEqual(
                    self.app.time_display.get(),
                    "{:02d}:{:02d}".format(seconds // 60, seconds % 60),
                )
                self.assertEqual(
                    self.app.session.duration_seconds,
                    seconds,
                )

    def test_single_later_character_does_not_jump_from_passage_start(self) -> None:
        reference = self.app.passage_text
        self.assertTrue(reference.startswith("Careful"))

        self.app.typing_area.focus_force()
        self.root.update()
        self._type_key("R")

        self.assertEqual(self.app._reference_cursor_position, 1)
        self.assertLess(
            self.app._reference_cursor_position,
            reference.index("R"),
        )
        self.assertEqual(
            tuple(
                str(index)
                for index in self.app.passage_display.tag_ranges(
                    "passage_current"
                )
            ),
            ("1.1", "1.2"),
        )
        self.assertFalse(hasattr(self.app, "reference_cursor_marker"))
        self.assertFalse(hasattr(self.app, "_cursor_blink_after_id"))
        self.assertIs(self.app.session.state, SessionState.RUNNING)

    def test_read_at_passage_start_does_not_match_a_later_occurrence(self) -> None:
        reference = self.app.passage_text
        self.app.typing_area.focus_force()
        self.root.update()

        for key in ("R", "e", "a", "d"):
            self._type_key(key)

        self.assertEqual(
            self.app.typing_area.get("1.0", "end-1c"),
            "Read",
        )
        self.assertLessEqual(self.app._reference_cursor_position, len("Read"))
        self.assertLess(
            self.app._reference_cursor_position,
            reference.index("Read"),
        )
        self.assertIs(self.app.session.state, SessionState.RUNNING)
        self.assertIsNone(self.app.final_metrics)

    def test_rapid_wrong_and_correct_input_does_not_move_highlight_backward(
        self,
    ) -> None:
        self._set_test_passage("abcdef")
        self._select_short_session()

        positions = []
        for key in ("b", "x", "a"):
            self._type_key(key)
            positions.append(self.app._reference_cursor_position)

        self.assertEqual(positions, [1, 2, 2])
        self.assertIs(self.app.session.state, SessionState.RUNNING)
        self.assertIsNone(self.app.final_metrics)

    def test_pending_alignment_updates_coalesce_to_latest_widget_state(
        self,
    ) -> None:
        self._set_test_passage("abcdef")
        self._select_short_session()

        with patch.object(
            self.app,
            "_check_passage_completion",
            wraps=self.app._check_passage_completion,
        ) as check_alignment:
            pending_callback = None
            for index, key in enumerate(("a", "b", "c")):
                self.app.typing_area.event_generate(
                    "<KeyPress>",
                    keysym=key,
                )
                if index == 0:
                    pending_callback = (
                        self.app._passage_completion_after_id
                    )
                else:
                    self.assertEqual(
                        self.app._passage_completion_after_id,
                        pending_callback,
                    )

            self.assertIsNotNone(pending_callback)
            self.assertEqual(
                self.app.typing_area.get("1.0", "end-1c"),
                "abc",
            )
            self.root.update()

            self.assertEqual(check_alignment.call_count, 1)

        self.assertEqual(self.app._reference_cursor_position, 3)
        self.assertEqual(self.app.typing_area.get("1.0", "insert"), "abc")
        self.assertIs(self.app.session.state, SessionState.RUNNING)

    def test_zero_delay_updates_keep_up_with_repeats_on_long_passage(
        self,
    ) -> None:
        repeated_keys = 100
        self._set_test_passage("z" * 754)
        self._select_short_session()
        key_count = 0

        def pump_key_events() -> None:
            nonlocal key_count
            if key_count < repeated_keys:
                self.app.typing_area.event_generate(
                    "<KeyPress>",
                    keysym="x",
                )
                key_count += 1
                self.root.after(0, pump_key_events)
            else:
                self.root.after(10, self.root.quit)

        with patch.object(
            self.app,
            "_check_passage_completion",
            wraps=self.app._check_passage_completion,
        ) as check_alignment:
            self.root.after(0, pump_key_events)
            self.root.mainloop()

        self.assertEqual(key_count, repeated_keys)
        self.assertEqual(
            self.app.typing_area.get("1.0", "end-1c"),
            "x" * repeated_keys,
        )
        self.assertGreater(check_alignment.call_count, 1)
        self.assertLessEqual(check_alignment.call_count, repeated_keys)
        self.assertEqual(self.app._reference_cursor_position, repeated_keys)
        self.assertIs(self.app.session.state, SessionState.RUNNING)
        self.assertIsNone(self.app.final_metrics)

    def test_unchanged_alignment_does_not_redraw_character_tags(self) -> None:
        self._set_test_passage("abc")
        self._select_short_session()
        self.app.typing_area.insert("1.0", "a")
        self.app.typing_area.mark_set("insert", "end-1c")
        self.app._start_session()
        self.app._check_passage_completion()

        with (
            patch.object(
                self.app.passage_display,
                "tag_add",
                wraps=self.app.passage_display.tag_add,
            ) as passage_add,
            patch.object(
                self.app.passage_display,
                "tag_remove",
                wraps=self.app.passage_display.tag_remove,
            ) as passage_remove,
            patch.object(
                self.app.typing_area,
                "tag_add",
                wraps=self.app.typing_area.tag_add,
            ) as typing_add,
            patch.object(
                self.app.typing_area,
                "tag_remove",
                wraps=self.app.typing_area.tag_remove,
            ) as typing_remove,
        ):
            self.app._check_passage_completion()

        self.assertEqual(passage_add.call_count, 0)
        self.assertEqual(passage_remove.call_count, 0)
        self.assertEqual(typing_add.call_count, 0)
        self.assertEqual(typing_remove.call_count, 0)

    def test_inserting_before_existing_text_updates_shifted_character_tags(
        self,
    ) -> None:
        self._set_test_passage("abc")
        self._select_short_session()
        self.app.typing_area.insert("1.0", "ab")
        self.app.typing_area.mark_set("insert", "end-1c")
        self.app._start_session()
        self.app._check_passage_completion()

        self.app.typing_area.mark_set("insert", "1.0")
        self.app.typing_area.insert("insert", "X")
        self.app._check_passage_completion()

        self.assertEqual(
            self.app.typing_area.get("1.0", "end-1c"),
            "Xab",
        )
        self.assertEqual(
            tuple(
                str(index)
                for index in self.app.typing_area.tag_ranges(
                    "typing_correct"
                )
            ),
            ("1.1", "1.3"),
        )
        self.assertEqual(
            tuple(
                str(index)
                for index in self.app.typing_area.tag_ranges(
                    "typing_incorrect"
                )
            ),
            ("1.0", "1.1"),
        )

    def test_duration_is_locked_while_running_and_restart_uses_selection(self) -> None:
        self.app.duration.set("240")
        self.app.duration_box.event_generate("<<ComboboxSelected>>")
        self.root.update()
        self.app.typing_area.focus_force()
        self.root.update()
        self._type_key("A")

        self.assertEqual(self.app.session.duration_seconds, 240)
        self.assertEqual(str(self.app.duration_box.cget("state")), "disabled")

        self.app.restart_button.invoke()
        self.root.update()
        self.assertEqual(str(self.app.duration_box.cget("state")), "readonly")
        self.assertEqual(self.app.duration.get(), "240")
        self.assertEqual(self.app.time_display.get(), "04:00")
        self.assertEqual(self.app.session.duration_seconds, 240)
        self.assertIs(self.app.session.state, SessionState.IDLE)

    def test_selecting_duration_after_completion_applies_on_restart(self) -> None:
        self._set_test_passage("a")
        self.app.typing_area.focus_force()
        self.root.update()
        self._type_key("a")
        self.assertIs(self.app.session.state, SessionState.COMPLETED)

        self.app.duration.set("300")
        self.app.duration_box.event_generate("<<ComboboxSelected>>")
        self.app.restart_button.invoke()
        self.root.update()

        self.assertEqual(self.app.session.duration_seconds, 300)
        self.assertEqual(self.app.time_display.get(), "05:00")
        self.assertIs(self.app.session.state, SessionState.IDLE)

    def test_category_switch_filters_and_clears_input(self) -> None:
        self.app.typing_area.insert("1.0", "previous input")
        self.app.category.set("Technology")
        self.app.category_box.event_generate("<<ComboboxSelected>>")
        self.root.update()

        self.assertEqual(self.app.category_box.cget("values"), PASSAGE_CATEGORIES)
        self.assertEqual(self.app.category.get(), "Technology")
        self.assertEqual(
            self.app.filtered_passages,
            get_passages_by_category("Technology"),
        )
        self.assertEqual(self.app.current_passage_index, 0)
        self.assertEqual(
            self.app.passage_title_display.get(),
            self.app.filtered_passages[0].title,
        )
        self.assertEqual(
            self.app.passage_position_display.get(),
            "01 / {:02d}".format(len(self.app.filtered_passages)),
        )
        self.assertEqual(
            self.app.passage_display.get("1.0", "end-1c"),
            self.app.filtered_passages[0].text,
        )
        self.assertEqual(self.app.typing_area.get("1.0", "end-1c"), "")
        self.assertIs(self.app.session.state, SessionState.IDLE)

    def test_category_navigation_and_random_stay_within_filter(self) -> None:
        self.app.category.set("Education")
        self.app.category_box.event_generate("<<ComboboxSelected>>")
        self.root.update()
        category_passages = get_passages_by_category("Education")
        self.assertEqual(self.app.filtered_passages, category_passages)

        self.app.previous_passage_button.invoke()
        self.root.update()
        self.assertEqual(self.app.current_passage_index, len(category_passages) - 1)
        self.assertEqual(
            self.app.passage_title_display.get(),
            category_passages[-1].title,
        )
        self.assertEqual(
            self.app.passage_position_display.get(),
            "{:02d} / {:02d}".format(
                len(category_passages),
                len(category_passages),
            ),
        )
        self.app.next_passage_button.invoke()
        self.root.update()
        self.assertEqual(self.app.current_passage_index, 0)

        with patch(
            "typing_master.ui.main_window.random.choice",
            side_effect=lambda candidates: candidates[-1],
        ) as choose:
            self.app.random_passage_button.invoke()

        self.assertNotEqual(
            self.app.current_passage_index,
            0,
        )
        self.assertTrue(
            all(
                category_passages[index].category == "Education"
                for index in choose.call_args.args[0]
            )
        )
        self.assertEqual(
            self.app.passage_title_display.get(),
            category_passages[self.app.current_passage_index].title,
        )

    def test_category_selection_is_locked_and_restart_preserves_selection(self) -> None:
        self.app.category.set("Business")
        self.app.category_box.event_generate("<<ComboboxSelected>>")
        self.root.update()
        self.app.next_passage_button.invoke()
        self.root.update()
        selected_passage = self.app.filtered_passages[
            self.app.current_passage_index
        ]
        self.app.typing_area.focus_force()
        self.root.update()
        self._type_key("B")

        self.assertEqual(str(self.app.category_box.cget("state")), "disabled")
        self.assertIs(self.app.session.state, SessionState.RUNNING)

        self.app.restart_button.invoke()
        self.root.update()
        self.assertEqual(str(self.app.category_box.cget("state")), "readonly")
        self.assertEqual(self.app.category.get(), "Business")
        self.assertIs(
            self.app.filtered_passages[self.app.current_passage_index],
            selected_passage,
        )
        self.assertEqual(
            self.app.passage_display.get("1.0", "end-1c"),
            selected_passage.text,
        )
        self.assertEqual(self.app.typing_area.get("1.0", "end-1c"), "")

    def test_correct_full_passage_finishes_and_renders_results_once(self) -> None:
        self._set_test_passage("abc")
        clock = self._select_short_session()

        with patch.object(
            self.app,
            "_display_final_metrics",
            wraps=self.app._display_final_metrics,
        ) as display_results:
            self._type_key("a")
            self._type_key("b")
            clock.advance(0.4)
            self._type_key("c")

            expected = calculate_metrics("abc", "abc", 0.4)
            self.assertIs(self.app.session.state, SessionState.COMPLETED)
            self.assertEqual(self.app.final_metrics, expected)
            self.assertEqual(self.app.typing_area.cget("state"), "disabled")
            self.assertTrue(self.app.results_card.winfo_ismapped())
            self.assertIsNone(self.app._countdown_after_id)
            self.assertEqual(display_results.call_count, 1)

            self.app._complete_test()
            self.assertEqual(display_results.call_count, 1)

        self._type_key("d")
        self.assertEqual(self.app.typing_area.get("1.0", "end-1c"), "abc")
        self.app.restart_button.invoke()
        self.root.update()
        self.assertIs(self.app.session.state, SessionState.IDLE)
        self.assertEqual(self.app.typing_area.cget("state"), "normal")
        self._type_key("a")
        self.assertEqual(self.app.typing_area.get("1.0", "end-1c"), "a")
        self.assertIs(self.app.session.state, SessionState.RUNNING)

    def test_repeated_keypresses_complete_without_keyrelease(self) -> None:
        self._set_test_passage("ddd")
        self._select_short_session()

        self.app.typing_area.event_generate("<KeyPress>", keysym="d")
        first_callback = self.app._passage_completion_after_id
        self.assertIsNotNone(first_callback)
        self.assertEqual(self.app.typing_area.get("1.0", "end-1c"), "d")

        self.app.typing_area.event_generate("<KeyPress>", keysym="d")
        self.assertEqual(self.app._passage_completion_after_id, first_callback)
        self.assertEqual(self.app.typing_area.get("1.0", "end-1c"), "dd")

        self.app.typing_area.event_generate("<KeyPress>", keysym="d")
        self.root.update()

        self.assertEqual(self.app.typing_area.get("1.0", "end-1c"), "ddd")
        self.assertIs(self.app.session.state, SessionState.COMPLETED)
        self.assertTrue(self.app.results_card.winfo_ismapped())
        self.assertIsNone(self.app._passage_completion_after_id)
        self.assertIsNone(self.app._countdown_after_id)

    def test_full_length_passage_with_mistakes_finishes(self) -> None:
        self._set_test_passage("dog")
        self._select_short_session()

        for key in ("d", "i", "g"):
            self._type_key(key)

        self.assertEqual(self.app.typing_area.get("1.0", "end-1c"), "dig")
        self.assertIs(self.app.session.state, SessionState.COMPLETED)
        self.assertIsNotNone(self.app.final_metrics)
        self.assertEqual(self.app.final_metrics.total_errors, 1)
        self.assertEqual(
            self.app.final_metrics,
            calculate_metrics("dog", "dig", self.app.session.elapsed_seconds),
        )

    def test_skipped_words_realign_to_later_text_and_complete(self) -> None:
        reference = "start the middle end continues across the next fields"
        typed = "start end continues across the next fields"
        self._set_test_passage(reference)
        self._select_short_session()
        self.app.typing_area.insert("1.0", typed)
        self.app.typing_area.mark_set("insert", "end-1c")
        self.app._start_session()

        self.app._check_passage_completion()

        self.assertIs(self.app.session.state, SessionState.COMPLETED)
        self.assertEqual(self.app._reference_cursor_position, len(reference))
        self.assertEqual(
            self.app.final_metrics,
            calculate_metrics(
                reference,
                typed,
                self.app.session.elapsed_seconds,
            ),
        )

    def test_equal_input_and_passage_lengths_do_not_force_completion(self) -> None:
        self._set_test_passage("abca")
        self._select_short_session()
        self.app.typing_area.insert("1.0", "aabc")
        self.app.typing_area.mark_set("insert", "end-1c")
        self.app._start_session()

        self.app._check_passage_completion()

        self.assertEqual(len("aabc"), len("abca"))
        self.assertEqual(self.app._reference_cursor_position, 3)
        self.assertIs(self.app.session.state, SessionState.RUNNING)
        self.assertIsNone(self.app.final_metrics)

    def test_ambiguous_repeated_text_does_not_finish_early(self) -> None:
        self._set_test_passage("ababaX")
        self._select_short_session()
        self.app.typing_area.insert("1.0", "aba")
        self.app.typing_area.mark_set("insert", "end-1c")
        self.app._start_session()

        self.app._check_passage_completion()

        self.assertIs(self.app.session.state, SessionState.RUNNING)
        self.assertLess(self.app._reference_cursor_position, len("ababaX"))
        self.assertIsNone(self.app.final_metrics)

    def test_live_highlighting_marks_skipped_reference_characters(self) -> None:
        self._set_test_passage("abcd")
        self._select_short_session()
        self.app.typing_area.insert("1.0", "acd")
        self.app.typing_area.mark_set("insert", "end-1c")
        self.app._start_session()
        self.app._check_passage_completion()

        ranges = self.app.passage_display.tag_ranges("passage_incorrect")
        self.assertEqual(len(ranges), 2)
        self.assertEqual(
            tuple(str(index) for index in ranges),
            ("1.1", "1.2"),
        )
        self.assertIs(self.app.session.state, SessionState.COMPLETED)

    def test_correct_incorrect_and_current_character_styles_are_distinct(
        self,
    ) -> None:
        self._set_test_passage("cat")
        self._select_short_session()
        self.app.typing_area.insert("1.0", "cX")
        self.app.typing_area.mark_set("insert", "end-1c")
        self.app._start_session()
        self.app._check_passage_completion()

        self.assertEqual(
            tuple(
                str(index)
                for index in self.app.passage_display.tag_ranges(
                    "passage_correct"
                )
            ),
            ("1.0", "1.1"),
        )
        self.assertEqual(
            tuple(
                str(index)
                for index in self.app.passage_display.tag_ranges(
                    "passage_incorrect"
                )
            ),
            ("1.1", "1.2"),
        )
        self.assertEqual(
            tuple(
                str(index)
                for index in self.app.passage_display.tag_ranges(
                    "passage_current"
                )
            ),
            ("1.2", "1.3"),
        )
        self.assertEqual(
            self.app.passage_display.tag_cget(
                "passage_correct",
                "foreground",
            ),
            COLOR_CORRECT,
        )
        self.assertEqual(
            self.app.passage_display.tag_cget(
                "passage_incorrect",
                "foreground",
            ),
            COLOR_INCORRECT,
        )
        self.assertEqual(
            self.app.passage_display.tag_cget(
                "passage_current",
                "background",
            ),
            COLOR_CURRENT_CHARACTER,
        )

    def test_empty_passage_completes_safely_after_first_typed_character(self) -> None:
        self._set_test_passage("")
        self._select_short_session()

        self._type_key("x")

        self.assertIs(self.app.session.state, SessionState.COMPLETED)
        self.assertEqual(self.app.typing_area.get("1.0", "end-1c"), "x")
        self.assertEqual(self.app.final_metrics.total_errors, 1)
        self.assertEqual(self.app.typing_area.cget("state"), "disabled")
        self.assertIsNone(self.app._countdown_after_id)

    def test_partial_passage_does_not_finish(self) -> None:
        self._set_test_passage("abc")
        self._select_short_session()

        self._type_key("a")
        self._type_key("b")

        self.assertIs(self.app.session.state, SessionState.RUNNING)
        self.assertIsNone(self.app.final_metrics)
        self.assertFalse(self.app.results_card.winfo_ismapped())
        self.assertIsNotNone(self.app._countdown_after_id)
        self.assertEqual(self.app.typing_area.cget("state"), "normal")

    def test_deleting_characters_before_completion_keeps_session_running(self) -> None:
        self._set_test_passage("abc")
        self._select_short_session()

        for key in ("a", "b", "BackSpace"):
            self._type_key(key)

        self.assertEqual(self.app.typing_area.get("1.0", "end-1c"), "a")
        self.assertEqual(self.app._reference_cursor_position, 1)
        self.assertEqual(
            tuple(
                str(index)
                for index in self.app.passage_display.tag_ranges(
                    "passage_current"
                )
            ),
            ("1.1", "1.2"),
        )
        self.assertIs(self.app.session.state, SessionState.RUNNING)
        self.assertIsNone(self.app.final_metrics)

        self._type_key("b")
        self._type_key("c")
        self.assertEqual(self.app.typing_area.get("1.0", "end-1c"), "abc")
        self.assertIs(self.app.session.state, SessionState.COMPLETED)

    def test_keyboard_paste_shortcuts_and_virtual_events_are_blocked(self) -> None:
        self.app.typing_area.focus_force()
        self.root.update()
        self._set_clipboard_text("clipboard text")

        for sequence in (
            "<Control-v>",
            "<Control-V>",
            "<Control-Shift-v>",
            "<Shift-Insert>",
            "<<Paste>>",
            "<<PasteSelection>>",
        ):
            with self.subTest(sequence=sequence):
                self.app.typing_area.event_generate(sequence)
                self.root.update()
                self.assertEqual(
                    self.app.typing_area.get("1.0", "end-1c"),
                    "",
                )
                self.assertIs(self.app.session.state, SessionState.IDLE)
                self.assertIsNone(self.app._countdown_after_id)

    def test_pointer_paste_and_drop_events_are_blocked(self) -> None:
        self.app.typing_area.focus_force()
        self.root.update()
        self._set_clipboard_text("clipboard text")

        for sequence in (
            "<Button-2>",
            "<ButtonRelease-2>",
            "<Button-3>",
            "<ButtonRelease-3>",
            "<<Drop>>",
        ):
            with self.subTest(sequence=sequence):
                self.app.typing_area.event_generate(sequence, x=10, y=10)
                self.root.update()
                self.assertEqual(
                    self.app.typing_area.get("1.0", "end-1c"),
                    "",
                )
                self.assertIs(self.app.session.state, SessionState.IDLE)

    def test_input_is_disabled_after_completion_and_reenabled_by_restart(self) -> None:
        clock = self._select_short_session()
        self._type_key("A")
        self.assertEqual(self.app.typing_area.cget("state"), "normal")
        self._expire_short_session(clock)

        self.assertEqual(self.app.typing_area.cget("state"), "disabled")
        completed_text = self.app.typing_area.get("1.0", "end-1c")
        self._type_key("B")
        self.app.typing_area.event_generate("<<Paste>>")
        self.root.update()
        self.assertEqual(
            self.app.typing_area.get("1.0", "end-1c"),
            completed_text,
        )

        self.app.restart_button.invoke()
        self.root.update()
        self.assertEqual(self.app.typing_area.cget("state"), "normal")
        self._type_key("B")
        self.assertEqual(self.app.typing_area.get("1.0", "end-1c"), "B")
        self.assertIs(self.app.session.state, SessionState.RUNNING)

    def test_focus_click_and_backspace_do_not_start_the_session(self) -> None:
        self.app.typing_area.focus_force()
        self.root.update()
        self.assertIs(self.app.session.state, SessionState.IDLE)

        self.app.typing_area.event_generate("<Button-1>", x=5, y=5)
        self.root.update()
        self._type_key("BackSpace")

        self.assertIs(self.app.session.state, SessionState.IDLE)
        self.assertIsNone(self.app._countdown_after_id)
        self.assertEqual(self.app.typing_area.get("1.0", "end-1c"), "")

    def test_passage_navigation_wraps_and_resets_ready_input(self) -> None:
        general_passages = get_passages_by_category("General")
        self.assertEqual(
            self.app.passage_position_display.get(),
            "01 / {:02d}".format(len(general_passages)),
        )
        self.assertEqual(
            self.app.passage_display.get("1.0", "end-1c"),
            general_passages[0].text,
        )

        self.app.typing_area.insert("1.0", "temporary text")
        self.app.previous_passage_button.invoke()
        self.root.update()
        self.assertEqual(self.app.current_passage_index, len(general_passages) - 1)
        self.assertEqual(
            self.app.passage_position_display.get(),
            "{:02d} / {:02d}".format(
                len(general_passages),
                len(general_passages),
            ),
        )
        self.assertEqual(
            self.app.passage_title_display.get(),
            general_passages[-1].title,
        )
        self.assertEqual(
            self.app.passage_display.get("1.0", "end-1c"),
            general_passages[-1].text,
        )
        self.assertEqual(self.app.passage_display.cget("state"), "disabled")
        self.assertEqual(self.app.typing_area.get("1.0", "end-1c"), "")
        self.assertIs(self.app.session.state, SessionState.IDLE)

        self.app.next_passage_button.invoke()
        self.root.update()
        self.assertEqual(self.app.current_passage_index, 0)
        self.assertEqual(
            self.app.passage_position_display.get(),
            "01 / {:02d}".format(len(general_passages)),
        )

        self.app.next_passage_button.invoke()
        self.app.restart_button.invoke()
        self.root.update()
        self.assertEqual(self.app.current_passage_index, 1)
        self.assertEqual(
            self.app.passage_display.get("1.0", "end-1c"),
            general_passages[1].text,
        )

    def test_random_passage_does_not_repeat_current(self) -> None:
        current_index = self.app.current_passage_index

        with patch(
            "typing_master.ui.main_window.random.choice",
            side_effect=lambda candidates: candidates[-1],
        ) as choose:
            self.app.random_passage_button.invoke()

        candidates = choose.call_args.args[0]
        self.assertNotIn(current_index, candidates)
        self.assertNotEqual(self.app.current_passage_index, current_index)
        self.assertEqual(
            self.app.passage_title_display.get(),
            self.app.filtered_passages[self.app.current_passage_index].title,
        )

    def test_passage_controls_are_disabled_while_running(self) -> None:
        clock = self._select_short_session()
        self._type_key("C")
        self.assertTrue(
            all(
                "disabled" in button.state()
                for button in self.app.passage_navigation_buttons
            )
        )

        self._expire_short_session(clock)
        self.assertTrue(
            all(
                "disabled" not in button.state()
                for button in self.app.passage_navigation_buttons
            )
        )

    def test_first_character_starts_once_and_is_in_final_metrics(self) -> None:
        clock = self._select_short_session()
        self.app.typing_area.focus_force()
        self.root.update()

        self._type_key("C")
        self.assertIs(self.app.session.state, SessionState.RUNNING)
        self.assertEqual(self.app.typing_area.get("1.0", "end-1c"), "C")
        self.assertEqual(self.app.time_display.get(), "00:01")
        callback_id = self.app._countdown_after_id
        self.assertIsNotNone(callback_id)

        for key in ("a", "space", "exclam", "Return", "BackSpace"):
            self._type_key(key)
        typed_text = "Ca !"
        self.assertEqual(
            self.app.typing_area.get("1.0", "end-1c"),
            typed_text,
        )
        self.assertEqual(self.app._countdown_after_id, callback_id)

        self._expire_short_session(clock)

        expected = calculate_metrics(PRACTICE_PASSAGE, typed_text, 1.0)
        self.assertIs(self.app.session.state, SessionState.COMPLETED)
        self.assertIsNotNone(self.app.final_metrics)
        self.assertEqual(self.app.final_metrics, expected)
        self.assertEqual(self.app.state_display.get(), "Completed")
        self.assertEqual(self.app.time_display.get(), "00:00")
        self.assertTrue(self.app.results_card.winfo_ismapped())
        self.assertEqual(
            self.app.result_values["net_wpm"].get(),
            "{:.1f}".format(expected.net_wpm),
        )
        self.assertEqual(
            self.app.result_values["raw_wpm"].get(),
            "{:.1f}".format(expected.raw_wpm),
        )
        self.assertEqual(
            self.app.result_values["accuracy"].get(),
            "{:.1f}%".format(expected.accuracy),
        )
        self.assertEqual(
            self.app.result_values["correct_characters"].get(),
            str(expected.correct_characters),
        )
        self.assertEqual(
            self.app.result_values["total_typed_characters"].get(),
            str(expected.total_typed_characters),
        )
        self.assertNotEqual(self.app.result_values["total_errors"].get(), "--")
        self.assertEqual(self.app.typing_area.cget("state"), "disabled")

        self.app.restart_button.invoke()
        self.root.update()
        self.assertIs(self.app.session.state, SessionState.IDLE)
        self.assertEqual(self.app.state_display.get(), "Ready")
        self.assertEqual(self.app.time_display.get(), "00:15")
        self.assertEqual(self.app.typing_area.get("1.0", "end-1c"), "")
        self.assertIsNone(self.app.final_metrics)
        self.assertFalse(self.app.results_card.winfo_ismapped())

        self._type_key("C")
        self.assertIs(self.app.session.state, SessionState.RUNNING)
        restarted_callback = self.app._countdown_after_id
        self.assertIsNotNone(restarted_callback)
        self._type_key("a")
        self.assertEqual(self.app._countdown_after_id, restarted_callback)
        self.app.restart_button.invoke()
        self.assertIsNone(self.app._countdown_after_id)
        self.assertIs(self.app.session.state, SessionState.IDLE)

    def test_empty_input_at_expiration_produces_zero_metrics(self) -> None:
        clock = self._select_short_session()
        self._type_key("C")
        self._type_key("BackSpace")
        self.assertEqual(self.app.typing_area.get("1.0", "end-1c"), "")

        self._expire_short_session(clock)

        self.assertIsNotNone(self.app.final_metrics)
        self.assertEqual(self.app.final_metrics.total_typed_characters, 0)
        self.assertEqual(self.app.final_metrics.raw_wpm, 0.0)
        self.assertEqual(self.app.final_metrics.net_wpm, 0.0)
        self.assertEqual(self.app.final_metrics.accuracy, 0.0)
        self.assertNotEqual(self.app.result_values["raw_wpm"].get(), "--")
        self.assertNotEqual(self.app.result_values["accuracy"].get(), "--")

    def test_scrollbar_mousewheel_and_resizing(self) -> None:
        self.root.geometry("900x600")
        self.root.update()

        self.assertTrue(self.app.vertical_scrollbar.winfo_viewable())
        self.assertLess(
            self.app.main_content.winfo_rooty(),
            self.app.content_canvas.winfo_rooty(),
        )
        scroll_bounds = self.app.content_canvas.bbox("all")
        self.assertIsNotNone(scroll_bounds)
        self.assertGreater(
            scroll_bounds[3],
            self.app.content_canvas.winfo_height(),
        )

        initial_canvas_position = self.app.content_canvas.yview()[0]
        initial_text_position = self.app.typing_area.yview()
        self.app.typing_area.event_generate("<MouseWheel>", delta=-120)
        self.root.update()
        self.assertGreater(
            self.app.content_canvas.yview()[0],
            initial_canvas_position,
        )
        self.assertEqual(self.app.typing_area.yview(), initial_text_position)

        self.root.geometry("820x600")
        self.root.update()
        canvas_window_width = int(
            self.app.content_canvas.itemcget(
                self.app._scroll_window_id,
                "width",
            )
        )
        self.assertEqual(canvas_window_width, self.app.content_canvas.winfo_width())
        self.assertTrue(self.app.restart_button.winfo_viewable())

    def test_professional_layout_at_requested_sizes(self) -> None:
        for width, height in ((1280, 720), (900, 600), (820, 600)):
            with self.subTest(size=(width, height)):
                self.root.geometry("{}x{}".format(width, height))
                self.root.update_idletasks()
                self.root.update()

                self.assertTrue(self.app.duration_box.winfo_viewable())
                self.assertTrue(self.app.status_label.winfo_viewable())
                self.assertTrue(self.app.restart_button.winfo_viewable())
                for widget in (
                    *self.app.passage_navigation_buttons,
                    self.app.category_box,
                ):
                    self.assertTrue(widget.winfo_viewable())
                    self.assertGreaterEqual(
                        widget.winfo_rootx(),
                        self.app.content_canvas.winfo_rootx(),
                    )
                    self.assertLessEqual(
                        widget.winfo_rootx() + widget.winfo_width(),
                        self.app.content_canvas.winfo_rootx()
                        + self.app.content_canvas.winfo_width(),
                    )
                for widget in (
                    self.app.duration_box,
                    self.app.status_label,
                    self.app.restart_button,
                ):
                    self.assertGreaterEqual(
                        widget.winfo_rootx(),
                        self.root.winfo_rootx(),
                    )
                    self.assertLessEqual(
                        widget.winfo_rootx() + widget.winfo_width(),
                        self.root.winfo_rootx() + self.root.winfo_width(),
                    )

                self.assertEqual(
                    self.app.passage_display.get("1.0", "end-1c"),
                    PRACTICE_PASSAGE,
                )
                self.assertEqual(self.app.passage_display.cget("state"), "disabled")
                self.assertIsNotNone(
                    self.app.passage_display.dlineinfo("end-1c"),
                )
                self.assertGreaterEqual(self.app.typing_area.winfo_height(), 300)
                self.assertEqual(
                    int(
                        self.app.content_canvas.itemcget(
                            self.app._scroll_window_id,
                            "width",
                        )
                    ),
                    self.app.content_canvas.winfo_width(),
                )

                widgets = list(self.app.toolbar.winfo_children())
                toolbar_text = []
                while widgets:
                    widget = widgets.pop()
                    widgets.extend(widget.winfo_children())
                    if widget.winfo_class() in ("TButton", "TLabel"):
                        toolbar_text.append(widget.cget("text"))
                self.assertNotIn("Start", toolbar_text)
                self.assertNotIn("Difficulty", toolbar_text)

                scroll_bounds = self.app.content_canvas.bbox("all")
                self.assertIsNotNone(scroll_bounds)
                if width == 1280:
                    self.assertLessEqual(
                        scroll_bounds[3],
                        self.app.content_canvas.winfo_height(),
                    )
                else:
                    self.assertGreater(
                        scroll_bounds[3],
                        self.app.content_canvas.winfo_height(),
                    )
                    self.assertTrue(
                        self.app.vertical_scrollbar.winfo_viewable(),
                    )


if __name__ == "__main__":
    unittest.main()
