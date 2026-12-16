"""Shared colors, typography, spacing, and ttk styles."""

import tkinter as tk
from tkinter import ttk


COLOR_BACKGROUND = "#f3f6fb"
COLOR_SURFACE = "#ffffff"
COLOR_SURFACE_MUTED = "#f8faff"
COLOR_TEXT = "#172033"
COLOR_MUTED = "#65718a"
COLOR_ACCENT = "#3157d5"
COLOR_ACCENT_ACTIVE = "#2546b8"
COLOR_CORRECT = "#237a48"
COLOR_INCORRECT = "#b42318"
COLOR_CURRENT_CHARACTER = "#ffe08a"
COLOR_BORDER = "#dce3ef"
COLOR_DISABLED = "#929db0"

FONT_TITLE = ("Segoe UI", 19, "bold")
FONT_SUBTITLE = ("Segoe UI", 11)
FONT_SECTION = ("Segoe UI", 12, "bold")
FONT_BODY = ("Segoe UI", 10)
FONT_PASSAGE = ("Segoe UI", 12)
FONT_SMALL = ("Segoe UI", 9)
FONT_METRIC = ("Segoe UI", 17, "bold")
FONT_TYPING = ("Consolas", 13)

WINDOW_PADDING = (20, 12)
CARD_PADDING = 14
SECTION_GAP = 12
CONTROL_GAP = 10
FIELD_GAP = 7
SMALL_GAP = 4
BUTTON_GAP = 10
METRIC_PADDING = (10, 7)
BUTTON_PADDING = (12, 7)


def configure_styles(root: tk.Tk) -> None:
    """Configure the application's shared window and ttk appearance."""
    root.configure(background=COLOR_BACKGROUND)
    style = ttk.Style(root)
    if "clam" in style.theme_names():
        style.theme_use("clam")

    style.configure("App.TFrame", background=COLOR_BACKGROUND)
    style.configure("Card.TFrame", background=COLOR_SURFACE)
    style.configure(
        "Title.TLabel",
        background=COLOR_BACKGROUND,
        foreground=COLOR_TEXT,
        font=FONT_TITLE,
    )
    style.configure(
        "Subtitle.TLabel",
        background=COLOR_BACKGROUND,
        foreground=COLOR_MUTED,
        font=FONT_SUBTITLE,
    )
    style.configure(
        "Status.TLabel",
        background=COLOR_BACKGROUND,
        foreground=COLOR_MUTED,
        font=("Segoe UI", 10, "bold"),
    )
    style.configure(
        "ToolbarMeta.TLabel",
        background=COLOR_BACKGROUND,
        foreground=COLOR_MUTED,
        font=FONT_SMALL,
    )
    style.configure(
        "ToolbarTimer.TLabel",
        background=COLOR_BACKGROUND,
        foreground=COLOR_ACCENT,
        font=FONT_METRIC,
    )
    style.configure(
        "Section.TLabel",
        background=COLOR_SURFACE,
        foreground=COLOR_TEXT,
        font=FONT_SECTION,
    )
    style.configure(
        "Body.TLabel",
        background=COLOR_SURFACE,
        foreground=COLOR_TEXT,
        font=FONT_BODY,
    )
    style.configure(
        "Hint.TLabel",
        background=COLOR_SURFACE,
        foreground=COLOR_MUTED,
        font=FONT_SMALL,
    )
    style.configure(
        "Footer.TLabel",
        background=COLOR_BACKGROUND,
        foreground=COLOR_MUTED,
        font=FONT_SMALL,
    )
    style.configure(
        "Passage.TLabel",
        background=COLOR_SURFACE_MUTED,
        foreground=COLOR_MUTED,
        font=FONT_BODY,
        padding=CARD_PADDING,
    )
    style.configure(
        "MetricValue.TLabel",
        background=COLOR_SURFACE,
        foreground=COLOR_ACCENT,
        font=FONT_METRIC,
    )
    style.configure(
        "MetricName.TLabel",
        background=COLOR_SURFACE,
        foreground=COLOR_MUTED,
        font=FONT_SMALL,
    )
    style.configure(
        "Primary.TButton",
        background=COLOR_ACCENT,
        foreground=COLOR_SURFACE,
        font=("Segoe UI", 10, "bold"),
        padding=BUTTON_PADDING,
        borderwidth=0,
    )
    style.map(
        "Primary.TButton",
        background=[
            ("disabled", COLOR_BORDER),
            ("active", COLOR_ACCENT_ACTIVE),
            ("!disabled", COLOR_ACCENT),
        ],
        foreground=[
            ("disabled", COLOR_DISABLED),
            ("!disabled", COLOR_SURFACE),
        ],
    )
    style.configure(
        "Secondary.TButton",
        background=COLOR_SURFACE,
        foreground=COLOR_TEXT,
        font=FONT_BODY,
        padding=BUTTON_PADDING,
    )
    style.map(
        "Secondary.TButton",
        foreground=[("disabled", COLOR_DISABLED)],
    )
    style.configure("TCombobox", padding=(8, 7))
