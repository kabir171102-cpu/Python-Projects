"""Static main window for Typing Speed Tester."""

import tkinter as tk
from tkinter import ttk

from .styles import (
    CARD_PADDING,
    BUTTON_GAP,
    COLOR_BORDER,
    COLOR_MUTED,
    COLOR_SURFACE_MUTED,
    COLOR_TEXT,
    CONTROL_GAP,
    FIELD_GAP,
    FONT_BODY,
    FONT_TYPING,
    METRIC_PADDING,
    SECTION_GAP,
    SMALL_GAP,
    WINDOW_PADDING,
    configure_styles,
)
from typing_master.passages import PRACTICE_PASSAGE


class TypingMasterApp:
    """Build the initial, non-functional Typing Speed Tester screen."""

    def __init__(self, root: tk.Tk) -> None:
        self.root = root
        self.root.title("Typing Speed Tester")
        self.root.geometry("1024x800")
        self.root.minsize(820, 700)
        self.root.resizable(True, True)

        configure_styles(self.root)
        self.duration = tk.StringVar(master=self.root, value="60")
        self.difficulty = tk.StringVar(master=self.root, value="Intermediate")
        self._build_window()

    def _build_window(self) -> None:
        content = ttk.Frame(
            self.root,
            style="App.TFrame",
            padding=WINDOW_PADDING,
        )
        content.pack(fill="both", expand=True)

        self._build_header(content)
        self._build_configuration(content)
        self._build_typing_area(content)
        self._build_statistics(content)
        self._build_actions(content)
        self._build_footer(content)

    @staticmethod
    def _build_header(parent: ttk.Frame) -> None:
        header = ttk.Frame(parent, style="App.TFrame")
        header.pack(fill="x", pady=(0, SECTION_GAP))
        ttk.Label(
            header,
            text="Typing Speed Tester",
            style="Title.TLabel",
        ).pack(anchor="w")
        ttk.Label(
            header,
            text="A focused space to practice accuracy, rhythm, and speed.",
            style="Subtitle.TLabel",
        ).pack(anchor="w", pady=(SMALL_GAP, 0))

    def _build_configuration(self, parent: ttk.Frame) -> None:
        card = ttk.Frame(
            parent,
            style="Card.TFrame",
            padding=CARD_PADDING,
        )
        card.pack(fill="x", pady=(0, SECTION_GAP))
        card.columnconfigure(0, weight=1)
        card.columnconfigure(1, weight=1)

        ttk.Label(
            card,
            text="Test configuration",
            style="Section.TLabel",
        ).grid(row=0, column=0, columnspan=2, sticky="w", pady=(0, CONTROL_GAP))

        ttk.Label(card, text="Duration", style="Body.TLabel").grid(
            row=1, column=0, sticky="w", padx=(0, CONTROL_GAP)
        )
        ttk.Label(card, text="Difficulty", style="Body.TLabel").grid(
            row=1, column=1, sticky="w"
        )

        ttk.Combobox(
            card,
            textvariable=self.duration,
            values=("15", "30", "60", "120"),
            state="readonly",
            width=14,
        ).grid(
            row=2,
            column=0,
            sticky="ew",
            padx=(0, CONTROL_GAP),
            pady=(SMALL_GAP, CONTROL_GAP),
        )
        ttk.Combobox(
            card,
            textvariable=self.difficulty,
            values=("Beginner", "Intermediate", "Advanced"),
            state="readonly",
            width=20,
        ).grid(
            row=2,
            column=1,
            sticky="ew",
            pady=(SMALL_GAP, CONTROL_GAP),
        )

        ttk.Label(
            card,
            text="Passage selection will be available in a later stage.",
            style="Hint.TLabel",
        ).grid(row=3, column=0, columnspan=2, sticky="w")

    def _build_typing_area(self, parent: ttk.Frame) -> None:
        card = ttk.Frame(
            parent,
            style="Card.TFrame",
            padding=CARD_PADDING,
        )
        card.pack(fill="both", expand=True, pady=(0, SECTION_GAP))

        ttk.Label(
            card,
            text="Practice passage",
            style="Section.TLabel",
        ).pack(anchor="w", pady=(0, FIELD_GAP))
        self.passage_text = PRACTICE_PASSAGE
        self.passage_display = tk.Text(
            card,
            height=4,
            wrap="word",
            font=FONT_BODY,
            padx=CONTROL_GAP,
            pady=FIELD_GAP,
            background=COLOR_SURFACE_MUTED,
            foreground=COLOR_TEXT,
            relief="flat",
            borderwidth=0,
            highlightthickness=0,
            takefocus=False,
        )
        self.passage_display.insert("1.0", self.passage_text)
        self.passage_display.configure(state="disabled")
        self.passage_display.pack(fill="x", pady=(0, SECTION_GAP))

        ttk.Label(
            card,
            text="Your typing",
            style="Section.TLabel",
        ).pack(anchor="w", pady=(0, FIELD_GAP))
        self.typing_area = tk.Text(
            card,
            height=5,
            wrap="word",
            undo=True,
            font=FONT_TYPING,
            padx=CONTROL_GAP,
            pady=FIELD_GAP,
            background=COLOR_SURFACE_MUTED,
            foreground=COLOR_MUTED,
            insertbackground=COLOR_TEXT,
            relief="solid",
            borderwidth=1,
            highlightthickness=1,
            highlightbackground=COLOR_BORDER,
            highlightcolor=COLOR_BORDER,
        )
        self.typing_area.pack(fill="both", expand=True)

    def _build_statistics(self, parent: ttk.Frame) -> None:
        statistics = ttk.Frame(parent, style="App.TFrame")
        statistics.pack(fill="x", pady=(0, SECTION_GAP))

        for index, label in enumerate(("TIME LEFT", "WPM", "ACCURACY", "ERRORS")):
            card = ttk.Frame(
                statistics,
                style="Card.TFrame",
                padding=METRIC_PADDING,
            )
            card.pack(
                side="left",
                fill="both",
                expand=True,
                padx=(0 if index == 0 else 8, 0),
            )
            ttk.Label(card, text="--", style="MetricValue.TLabel").pack(
                anchor="w"
            )
            ttk.Label(card, text=label, style="MetricName.TLabel").pack(
                anchor="w", pady=(SMALL_GAP, 0)
            )

    def _build_actions(self, parent: ttk.Frame) -> None:
        actions = ttk.Frame(parent, style="App.TFrame")
        actions.pack(fill="x", pady=(0, SECTION_GAP))
        self.start_button = ttk.Button(
            actions,
            text="Start Test",
            style="Primary.TButton",
            state="disabled",
        )
        self.start_button.pack(side="right")
        self.restart_button = ttk.Button(
            actions,
            text="Restart",
            style="Secondary.TButton",
            command=self.restart_input,
        )
        self.restart_button.pack(side="right", padx=(0, BUTTON_GAP))

    def restart_input(self) -> None:
        """Clear only typed text and return focus to the input area."""
        self.typing_area.delete("1.0", "end")
        self.typing_area.focus_set()

    @staticmethod
    def _build_footer(parent: ttk.Frame) -> None:
        footer = ttk.Frame(parent, style="App.TFrame")
        footer.pack(fill="x")
        ttk.Label(
            footer,
            text="Typing Speed Tester  •  Version 0.1",
            style="Footer.TLabel",
        ).pack(anchor="center")
