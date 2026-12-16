"""Tkinter main window for the Typing Speed Tester."""

import math
import random
import tkinter as tk
from tkinter import ttk

from typing_master.engine import (
    MetricsResult,
    SessionState,
    TypingSession,
    calculate_metrics,
)
from typing_master.engine.comparison import (
    LiveAlignmentResult,
    LiveTextAlignment,
)
from typing_master.passage_library import (
    PASSAGES,
    PASSAGE_CATEGORIES,
    get_passages_by_category,
)

from .styles import (
    BUTTON_GAP,
    COLOR_BACKGROUND,
    COLOR_BORDER,
    COLOR_CORRECT,
    COLOR_CURRENT_CHARACTER,
    COLOR_INCORRECT,
    COLOR_MUTED,
    COLOR_SURFACE,
    COLOR_TEXT,
    CONTROL_GAP,
    FIELD_GAP,
    FONT_BODY,
    FONT_PASSAGE,
    FONT_TYPING,
    METRIC_PADDING,
    SECTION_GAP,
    SMALL_GAP,
    WINDOW_PADDING,
    configure_styles,
)


class TypingMasterApp:
    """Build the Typing Speed Tester interface and manage its test session."""

    def __init__(self, root: tk.Tk) -> None:
        self.root = root
        self.root.title("Typing Speed Tester")
        self.root.geometry("1200x680")
        self.root.minsize(820, 560)
        self.root.resizable(True, True)

        configure_styles(self.root)
        self.passages = PASSAGES
        self.category = tk.StringVar(
            master=self.root,
            value=self.passages[0].category,
        )
        self.filtered_passages = get_passages_by_category(self.category.get())
        self.current_passage_index = 0
        self.passage_title_display = tk.StringVar(
            master=self.root,
            value=self.filtered_passages[0].title,
        )
        self.passage_position_display = tk.StringVar(
            master=self.root,
            value=self._format_passage_position(0),
        )
        self.duration = tk.StringVar(master=self.root, value="60")
        self.state_display = tk.StringVar(master=self.root, value="Ready")
        self.time_display = tk.StringVar(
            master=self.root,
            value=self._format_time(int(self.duration.get())),
        )
        self.session = TypingSession(int(self.duration.get()))
        self.final_metrics: MetricsResult | None = None
        self.result_values = {
            "net_wpm": tk.StringVar(master=self.root, value="--"),
            "raw_wpm": tk.StringVar(master=self.root, value="--"),
            "accuracy": tk.StringVar(master=self.root, value="--"),
            "total_errors": tk.StringVar(master=self.root, value="--"),
            "correct_characters": tk.StringVar(master=self.root, value="--"),
            "total_typed_characters": tk.StringVar(
                master=self.root,
                value="--",
            ),
        }
        self.error_breakdown_display = tk.StringVar(
            master=self.root,
            value="",
        )
        self._countdown_after_id: str | None = None
        self._passage_completion_after_id: str | None = None
        self._closed = False

        self.root.protocol("WM_DELETE_WINDOW", self._on_close)
        self._build_window()
        self._alignment_tracker = LiveTextAlignment(self.passage_text)
        self._reference_cursor_position = 0
        initial_alignment = self._alignment_tracker.update("")
        self._last_alignment_snapshot: tuple[str, int] | None = ("", 0)
        self._last_alignment_result: LiveAlignmentResult | None = (
            initial_alignment
        )
        self._apply_live_alignment(initial_alignment)
        self.root.bind("<MouseWheel>", self._on_mousewheel, add="+")
        for widget in (
            self.passage_display,
            self.typing_area,
            self.duration_box,
        ):
            widget.bind("<MouseWheel>", self._on_mousewheel, add="+")
        self.typing_area.bind("<KeyPress>", self._on_typing_key, add="+")
        self.typing_area.bind(
            "<ButtonRelease-1>",
            self._on_typing_caret_moved,
            add="+",
        )
        self._bind_typing_input_protection()

    @staticmethod
    def _format_time(remaining_seconds: float) -> str:
        displayed_seconds = math.ceil(max(0.0, remaining_seconds))
        minutes, seconds = divmod(displayed_seconds, 60)
        return f"{minutes:02d}:{seconds:02d}"

    def _format_passage_position(self, index: int) -> str:
        return f"{index + 1:02d} / {len(self.filtered_passages):02d}"

    def _build_window(self) -> None:
        self._build_toolbar()
        ttk.Separator(self.root, orient="horizontal").pack(fill="x")

        self.main_content = ttk.Frame(
            self.root,
            style="App.TFrame",
            padding=(WINDOW_PADDING[0], 10, WINDOW_PADDING[0], 12),
        )
        self.main_content.pack(fill="both", expand=True)
        self._build_scrollable_content(self.main_content)

    def _build_toolbar(self) -> None:
        self.toolbar = ttk.Frame(
            self.root,
            style="App.TFrame",
            padding=(WINDOW_PADDING[0], 9),
        )
        self.toolbar.pack(fill="x")

        ttk.Label(
            self.toolbar,
            text="Typing Speed Tester",
            style="Title.TLabel",
        ).pack(side="left", anchor="center")

        self.restart_button = ttk.Button(
            self.toolbar,
            text="Restart",
            style="Secondary.TButton",
            command=self.restart_test,
        )
        self.restart_button.pack(side="right")

        status = ttk.Frame(self.toolbar, style="App.TFrame")
        status.pack(side="right", padx=(0, CONTROL_GAP))
        ttk.Label(status, text="STATUS", style="ToolbarMeta.TLabel").pack(
            anchor="e"
        )
        self.status_label = ttk.Label(
            status,
            textvariable=self.state_display,
            style="Status.TLabel",
        )
        self.status_label.pack(anchor="e", pady=(SMALL_GAP, 0))

        timer = ttk.Frame(self.toolbar, style="App.TFrame")
        timer.pack(side="right", padx=(0, CONTROL_GAP))
        ttk.Label(timer, text="TIME LEFT", style="ToolbarMeta.TLabel").pack(
            anchor="e"
        )
        ttk.Label(
            timer,
            textvariable=self.time_display,
            style="ToolbarTimer.TLabel",
        ).pack(anchor="e", pady=(SMALL_GAP, 0))

        duration = ttk.Frame(self.toolbar, style="App.TFrame")
        duration.pack(side="right", padx=(0, CONTROL_GAP))
        ttk.Label(duration, text="Duration", style="Body.TLabel").pack(
            side="left",
            padx=(0, SMALL_GAP),
        )
        self.duration_box = ttk.Combobox(
            duration,
            textvariable=self.duration,
            values=("15", "30", "60", "120", "180", "240", "300"),
            state="readonly",
            width=5,
        )
        self.duration_box.pack(side="left")
        self.duration_box.bind(
            "<<ComboboxSelected>>",
            self._on_duration_selected,
        )

    def _build_scrollable_content(self, parent: ttk.Frame) -> None:
        viewport = ttk.Frame(parent, style="App.TFrame")
        viewport.pack(fill="both", expand=True)

        self.content_canvas = tk.Canvas(
            viewport,
            background=COLOR_BACKGROUND,
            borderwidth=0,
            highlightthickness=0,
        )
        self.vertical_scrollbar = ttk.Scrollbar(
            viewport,
            orient="vertical",
            command=self.content_canvas.yview,
        )
        self.content_canvas.configure(
            yscrollcommand=self.vertical_scrollbar.set,
        )
        self.vertical_scrollbar.pack(side="right", fill="y")
        self.content_canvas.pack(side="left", fill="both", expand=True)

        self.scroll_content = ttk.Frame(
            self.content_canvas,
            style="App.TFrame",
        )
        self._scroll_window_id = self.content_canvas.create_window(
            (0, 0),
            window=self.scroll_content,
            anchor="nw",
        )
        self.scroll_content.bind(
            "<Configure>",
            self._update_scroll_region,
        )
        self.content_canvas.bind(
            "<Configure>",
            self._resize_scroll_content,
        )

        self._build_practice_area(self.scroll_content)
        self._build_results(self.scroll_content)

    def _build_practice_area(self, parent: ttk.Frame) -> None:
        passage_section = ttk.Frame(
            parent,
            style="Card.TFrame",
            padding=(CONTROL_GAP, FIELD_GAP),
        )
        passage_section.pack(fill="x", pady=(0, SECTION_GAP))
        passage_header = ttk.Frame(passage_section, style="Card.TFrame")
        passage_header.pack(fill="x", pady=(0, SMALL_GAP))
        ttk.Label(
            passage_header,
            textvariable=self.passage_title_display,
            style="Section.TLabel",
        ).pack(side="left")
        ttk.Label(
            passage_header,
            textvariable=self.passage_position_display,
            style="MetricName.TLabel",
        ).pack(side="left", padx=(SMALL_GAP, 0))

        self.random_passage_button = ttk.Button(
            passage_header,
            text="Random",
            style="Secondary.TButton",
            command=self._select_random_passage,
        )
        self.random_passage_button.pack(side="right")
        self.next_passage_button = ttk.Button(
            passage_header,
            text="Next",
            style="Secondary.TButton",
            command=self._select_next_passage,
        )
        self.next_passage_button.pack(side="right", padx=(0, SMALL_GAP))
        self.previous_passage_button = ttk.Button(
            passage_header,
            text="Previous",
            style="Secondary.TButton",
            command=self._select_previous_passage,
        )
        self.previous_passage_button.pack(side="right", padx=(0, SMALL_GAP))
        self.passage_navigation_buttons = (
            self.previous_passage_button,
            self.next_passage_button,
            self.random_passage_button,
        )

        category = ttk.Frame(passage_header, style="Card.TFrame")
        category.pack(side="right", padx=(0, CONTROL_GAP))
        ttk.Label(category, text="Category", style="Body.TLabel").pack(
            side="left",
            padx=(0, SMALL_GAP),
        )
        self.category_box = ttk.Combobox(
            category,
            textvariable=self.category,
            values=PASSAGE_CATEGORIES,
            state="readonly",
            width=11,
        )
        self.category_box.pack(side="left")
        self.category_box.bind(
            "<<ComboboxSelected>>",
            self._on_category_selected,
        )

        self.passage_text = self.filtered_passages[
            self.current_passage_index
        ].text
        self.passage_display = tk.Text(
            passage_section,
            height=5,
            wrap="word",
            font=FONT_PASSAGE,
            spacing1=3,
            spacing3=3,
            padx=4,
            pady=4,
            background=COLOR_SURFACE,
            foreground=COLOR_TEXT,
            relief="flat",
            borderwidth=0,
            highlightthickness=0,
            takefocus=False,
        )
        self.passage_display.insert("1.0", self.passage_text)
        self.passage_display.configure(state="disabled")
        self.passage_display.tag_configure(
            "passage_correct",
            foreground=COLOR_CORRECT,
        )
        self.passage_display.tag_configure(
            "passage_incorrect",
            foreground=COLOR_INCORRECT,
            underline=True,
        )
        self.passage_display.tag_configure(
            "passage_current",
            background=COLOR_CURRENT_CHARACTER,
        )
        self.passage_display.pack(fill="x")

        typing_section = ttk.Frame(
            parent,
            style="Card.TFrame",
            padding=(CONTROL_GAP, FIELD_GAP),
        )
        typing_section.pack(fill="both", expand=True)
        ttk.Label(
            typing_section,
            text="Your typing",
            style="Section.TLabel",
        ).pack(anchor="w", pady=(0, SMALL_GAP))

        self.typing_area = tk.Text(
            typing_section,
            height=16,
            wrap="word",
            undo=True,
            font=FONT_TYPING,
            padx=10,
            pady=8,
            background=COLOR_SURFACE,
            foreground=COLOR_TEXT,
            insertbackground=COLOR_TEXT,
            relief="solid",
            borderwidth=1,
            highlightthickness=1,
            highlightbackground=COLOR_BORDER,
            highlightcolor=COLOR_BORDER,
        )
        self.typing_area.pack(fill="both", expand=True)
        self.typing_area.tag_configure(
            "typing_correct",
            foreground=COLOR_CORRECT,
        )
        self.typing_area.tag_configure(
            "typing_incorrect",
            foreground=COLOR_INCORRECT,
            underline=True,
        )

    def _build_results(self, parent: ttk.Frame) -> None:
        self.results_card = ttk.Frame(
            parent,
            style="Card.TFrame",
            padding=(CONTROL_GAP, FIELD_GAP),
        )
        ttk.Label(
            self.results_card,
            text="Final results",
            style="Section.TLabel",
        ).pack(anchor="w", pady=(0, FIELD_GAP))

        values = ttk.Frame(self.results_card, style="Card.TFrame")
        values.pack(fill="x")
        for column in range(3):
            values.columnconfigure(column, weight=1)

        metrics = (
            ("net_wpm", "Net WPM"),
            ("raw_wpm", "Raw WPM"),
            ("accuracy", "Accuracy"),
            ("total_errors", "Total errors"),
            ("correct_characters", "Correct characters"),
            ("total_typed_characters", "Total typed characters"),
        )
        for index, (key, label) in enumerate(metrics):
            metric = ttk.Frame(values, style="Card.TFrame")
            metric.grid(
                row=index // 3,
                column=index % 3,
                sticky="nsew",
                padx=(0 if index % 3 == 0 else CONTROL_GAP, 0),
                pady=(0, FIELD_GAP),
            )
            ttk.Label(
                metric,
                textvariable=self.result_values[key],
                style="MetricValue.TLabel",
            ).pack(anchor="w")
            ttk.Label(
                metric,
                text=label,
                style="MetricName.TLabel",
            ).pack(anchor="w", pady=(SMALL_GAP, 0))

        ttk.Label(
            self.results_card,
            textvariable=self.error_breakdown_display,
            style="Hint.TLabel",
        ).pack(anchor="w", pady=(SMALL_GAP, 0))
        self.results_card.pack(fill="x", pady=(0, SECTION_GAP))
        self.results_card.pack_forget()

    def _update_scroll_region(self, _event: tk.Event | None = None) -> None:
        if self._closed:
            return

        viewport_height = self.content_canvas.winfo_height()
        content_height = max(
            self.scroll_content.winfo_reqheight(),
            viewport_height,
        )
        self.content_canvas.itemconfigure(
            self._scroll_window_id,
            height=content_height,
        )
        bounds = self.content_canvas.bbox("all")
        self.content_canvas.configure(
            scrollregion=bounds if bounds is not None else (0, 0, 0, 0),
        )

    def _resize_scroll_content(self, event: tk.Event) -> None:
        self.content_canvas.itemconfigure(
            self._scroll_window_id,
            width=event.width,
        )

    def _on_mousewheel(self, event: tk.Event) -> str:
        if self._closed or event.delta == 0:
            return "break"

        scroll_units = -int(event.delta / 120)
        if scroll_units == 0:
            scroll_units = -1 if event.delta > 0 else 1
        self.content_canvas.yview_scroll(scroll_units, "units")
        return "break"

    def _on_duration_selected(self, _event: tk.Event) -> None:
        if self.session.state is SessionState.IDLE:
            duration_seconds = int(self.duration.get())
            self.session = TypingSession(duration_seconds)
            self.time_display.set(self._format_time(duration_seconds))

    def _on_category_selected(self, _event: tk.Event) -> None:
        if self.session.state is SessionState.RUNNING:
            return

        category = self.category.get()
        filtered_passages = get_passages_by_category(category)
        if not filtered_passages:
            return

        self.filtered_passages = filtered_passages
        self._select_passage(0)

    def _on_typing_key(self, event: tk.Event) -> None:
        if self._closed:
            return

        state = self.session.state
        if state is SessionState.COMPLETED:
            self._complete_test()
            return
        if state is SessionState.IDLE:
            character = getattr(event, "char", "")
            is_enter = event.keysym in ("Return", "KP_Enter")
            if is_enter or (character and character.isprintable()):
                self._start_session()

        if self.session.state is SessionState.RUNNING:
            self._schedule_passage_completion_check()

    def _on_typing_caret_moved(self, _event: tk.Event) -> None:
        if self.session.state is SessionState.RUNNING:
            self._schedule_passage_completion_check()

    def _schedule_passage_completion_check(self) -> None:
        if self._closed or self._passage_completion_after_id is not None:
            return
        self._passage_completion_after_id = self.root.after(
            0,
            self._check_passage_completion
        )

    def _check_passage_completion(self) -> None:
        self._passage_completion_after_id = None
        if self._closed:
            return

        state = self.session.state
        if state is SessionState.COMPLETED:
            self._complete_test()
            return
        if state is not SessionState.RUNNING:
            return

        typed_text = self.typing_area.get("1.0", "end-1c")
        typed_prefix = self.typing_area.get("1.0", "insert")
        snapshot = (typed_text, len(typed_prefix))
        if snapshot != self._last_alignment_snapshot:
            alignment = self._alignment_tracker.update(
                typed_text,
                len(typed_prefix),
            )
            self._last_alignment_snapshot = snapshot
            self._last_alignment_result = alignment
            self._reference_cursor_position = alignment.reference_cursor
            self._apply_live_alignment(alignment)
        else:
            alignment = self._last_alignment_result
            if alignment is None:
                raise RuntimeError("Cached alignment result is missing")

        if (
            alignment.reference_cursor == len(self.passage_text)
            and not alignment.ambiguous
        ):
            self.session.finish()
            self._complete_test()

    def _apply_live_alignment(
        self,
        alignment: LiveAlignmentResult,
    ) -> None:
        self._update_character_tag(
            self.passage_display,
            "passage_correct",
            alignment.correct_reference_indices,
        )
        self._update_character_tag(
            self.passage_display,
            "passage_incorrect",
            alignment.incorrect_reference_indices,
        )
        self._update_character_tag(
            self.typing_area,
            "typing_correct",
            alignment.correct_typed_indices,
        )
        self._update_character_tag(
            self.typing_area,
            "typing_incorrect",
            alignment.incorrect_typed_indices,
        )
        current_indices = (
            (alignment.reference_cursor,)
            if alignment.reference_cursor < len(self.passage_text)
            else ()
        )
        self._update_character_tag(
            self.passage_display,
            "passage_current",
            current_indices,
        )
        if alignment.reference_cursor < len(self.passage_text):
            current_index = (
                f"1.0 + {alignment.reference_cursor} chars"
            )
            self.passage_display.see(current_index)

    def _update_character_tag(
        self,
        widget: tk.Text,
        tag: str,
        character_indices: tuple[int, ...],
    ) -> None:
        expected_ranges = tuple(
            (
                widget.index(f"1.0 + {start} chars"),
                widget.index(f"1.0 + {end} chars"),
            )
            for start, end in self._character_tag_ranges(
                tuple(sorted(set(character_indices)))
            )
        )
        existing_ranges = widget.tag_ranges(tag)
        existing_pairs = tuple(
            (
                str(existing_ranges[index]),
                str(existing_ranges[index + 1]),
            )
            for index in range(0, len(existing_ranges), 2)
        )
        if expected_ranges == existing_pairs:
            return

        for start, end in existing_pairs:
            widget.tag_remove(tag, start, end)
        for start, end in expected_ranges:
            widget.tag_add(tag, start, end)

    @staticmethod
    def _character_tag_ranges(
        character_indices: tuple[int, ...],
    ) -> tuple[tuple[int, int], ...]:
        if not character_indices:
            return ()

        ranges = []
        ordered_indices = sorted(character_indices)
        range_start = ordered_indices[0]
        previous_index = range_start
        for index in ordered_indices[1:]:
            if index != previous_index + 1:
                ranges.append((range_start, previous_index + 1))
                range_start = index
            previous_index = index
        ranges.append((range_start, previous_index + 1))
        return tuple(ranges)

    def _bind_typing_input_protection(self) -> None:
        blocked_sequences = (
            "<Control-v>",
            "<Control-V>",
            "<Control-Shift-v>",
            "<Control-Shift-V>",
            "<Shift-Insert>",
            "<<Paste>>",
            "<<PasteSelection>>",
            "<<Drop>>",
            "<Button-2>",
            "<ButtonRelease-2>",
            "<Button-3>",
            "<ButtonRelease-3>",
        )
        for sequence in blocked_sequences:
            self.typing_area.bind(
                sequence,
                self._block_paste_or_drop,
                add="+",
            )

    @staticmethod
    def _block_paste_or_drop(_event: tk.Event) -> str:
        return "break"

    def _start_session(self) -> None:
        if self._closed or self.session.state is not SessionState.IDLE:
            return

        self.session.start()
        self.state_display.set("Running")
        self.duration_box.configure(state="disabled")
        self.category_box.configure(state="disabled")
        self._set_passage_navigation_enabled(False)
        self.time_display.set(
            self._format_time(self.session.remaining_seconds)
        )
        self._schedule_countdown()

    def _schedule_countdown(self) -> None:
        if self._closed or self._countdown_after_id is not None:
            return
        self._countdown_after_id = self.root.after(
            1000,
            self._update_countdown,
        )

    def _update_countdown(self) -> None:
        self._countdown_after_id = None
        if self._closed:
            return

        remaining_seconds = self.session.remaining_seconds
        self.time_display.set(self._format_time(remaining_seconds))
        if remaining_seconds <= 0:
            self._complete_test()
        else:
            self._schedule_countdown()

    def _complete_test(self) -> None:
        if (
            self._closed
            or self.session.state is not SessionState.COMPLETED
            or self.final_metrics is not None
        ):
            return

        self._cancel_passage_completion_check()
        self._cancel_countdown()
        self.state_display.set("Completed")
        self.time_display.set("00:00")
        self.duration_box.configure(state="readonly")
        self.category_box.configure(state="readonly")
        self._set_passage_navigation_enabled(True)
        self.typing_area.configure(state="disabled")

        typed_text = self.typing_area.get("1.0", "end-1c")
        self.final_metrics = calculate_metrics(
            self.passage_text,
            typed_text,
            self.session.elapsed_seconds,
        )
        self._display_final_metrics(self.final_metrics)
        self.results_card.pack(
            fill="x",
            pady=(0, SECTION_GAP),
        )
        self.scroll_content.update_idletasks()
        self._update_scroll_region()
        self.content_canvas.yview_moveto(1.0)

    def _display_final_metrics(self, metrics: MetricsResult) -> None:
        self.result_values["net_wpm"].set(f"{metrics.net_wpm:.1f}")
        self.result_values["raw_wpm"].set(f"{metrics.raw_wpm:.1f}")
        self.result_values["accuracy"].set(f"{metrics.accuracy:.1f}%")
        self.result_values["total_errors"].set(str(metrics.total_errors))
        self.result_values["correct_characters"].set(
            str(metrics.correct_characters)
        )
        self.result_values["total_typed_characters"].set(
            str(metrics.total_typed_characters)
        )
        self.error_breakdown_display.set(
            "Substitutions: {}  |  Insertions: {}  |  Deletions: {}".format(
                metrics.substitutions,
                metrics.insertions,
                metrics.deletions,
            )
        )

    def _select_previous_passage(self) -> None:
        if self.session.state is SessionState.RUNNING:
            return
        index = (self.current_passage_index - 1) % len(self.filtered_passages)
        self._select_passage(index)

    def _select_next_passage(self) -> None:
        if self.session.state is SessionState.RUNNING:
            return
        index = (self.current_passage_index + 1) % len(self.filtered_passages)
        self._select_passage(index)

    def _select_random_passage(self) -> None:
        if self.session.state is SessionState.RUNNING:
            return
        candidates = [
            index
            for index in range(len(self.filtered_passages))
            if index != self.current_passage_index
        ]
        if candidates:
            self._select_passage(random.choice(candidates))

    def _select_passage(self, index: int) -> None:
        if (
            self._closed
            or self.session.state is SessionState.RUNNING
            or not self.filtered_passages
        ):
            return

        self.current_passage_index = index % len(self.filtered_passages)
        passage = self.filtered_passages[self.current_passage_index]
        self.passage_text = passage.text
        self.passage_title_display.set(passage.title)
        self.passage_position_display.set(
            self._format_passage_position(self.current_passage_index)
        )
        self.passage_display.configure(state="normal")
        self.passage_display.delete("1.0", "end")
        self.passage_display.insert("1.0", self.passage_text)
        self.passage_display.configure(state="disabled")
        self.restart_test()

    def _set_passage_navigation_enabled(self, enabled: bool) -> None:
        state = "normal" if enabled else "disabled"
        for button in self.passage_navigation_buttons:
            button.configure(state=state)

    def restart_test(self) -> None:
        self._cancel_passage_completion_check()
        self._cancel_countdown()
        self._alignment_tracker = LiveTextAlignment(self.passage_text)
        self._reference_cursor_position = 0
        self._last_alignment_snapshot = None
        self._last_alignment_result = None
        duration_seconds = int(self.duration.get())
        self.session = TypingSession(duration_seconds)
        self.final_metrics = None
        self.state_display.set("Ready")
        self.time_display.set(self._format_time(duration_seconds))
        self.duration_box.configure(state="readonly")
        self.category_box.configure(state="readonly")
        self._set_passage_navigation_enabled(True)
        self.typing_area.configure(state="normal")
        self.typing_area.delete("1.0", "end")
        for value in self.result_values.values():
            value.set("--")
        self.error_breakdown_display.set("")
        self.results_card.pack_forget()
        self.scroll_content.update_idletasks()
        self._update_scroll_region()
        self.content_canvas.yview_moveto(0.0)
        self.typing_area.focus_set()
        initial_alignment = self._alignment_tracker.update("")
        self._last_alignment_snapshot = ("", 0)
        self._last_alignment_result = initial_alignment
        self._apply_live_alignment(initial_alignment)

    def _cancel_countdown(self) -> None:
        if self._countdown_after_id is not None:
            self.root.after_cancel(self._countdown_after_id)
            self._countdown_after_id = None

    def _cancel_passage_completion_check(self) -> None:
        if self._passage_completion_after_id is not None:
            self.root.after_cancel(self._passage_completion_after_id)
            self._passage_completion_after_id = None

    def _on_close(self) -> None:
        self._closed = True
        self._cancel_passage_completion_check()
        self._cancel_countdown()
        self.root.destroy()
