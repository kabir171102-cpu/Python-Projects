"""A polished, timed typing-speed test built with Python's standard library."""

from dataclasses import dataclass
import random
import time
import tkinter as tk
from tkinter import ttk


PASSAGES = {
    "Beginner": [
        "Small steps each day can lead to great achievements.",
        "Take a deep breath, stay focused, and do your best.",
        "A calm mind makes it easier to learn something new.",
    ],
    "Intermediate": [
        "Strong habits are built through patience, practice, and steady effort.",
        "Clear communication turns good ideas into meaningful progress.",
        "Curiosity helps us discover better ways to solve familiar problems.",
    ],
    "Advanced": [
        "Thoughtful preparation transforms challenging goals into achievable milestones.",
        "Precision, consistency, and adaptability are essential skills in a changing world.",
        "The most reliable progress comes from deliberate practice and honest reflection.",
    ],
}
DURATIONS = (15, 30, 60, 120, 180, 240, 300) # seconds
BACKGROUND = "#f3f6fb"
FOREGROUND = "#172033"
ACCENT = "#3157d5"
MUTED = "#65718a"


@dataclass(frozen=True)
class TestResult:
    raw_wpm: float
    net_wpm: float
    accuracy: float
    correct_characters: int
    errors: int


def calculate_results(reference: str, typed: str, elapsed_seconds: float) -> TestResult:
    """Calculate standard typing metrics from the text entered so far."""
    elapsed_minutes = max(elapsed_seconds, 1.0) / 60
    correct = sum(
        1 for index, character in enumerate(typed)
        if index < len(reference) and character == reference[index]
    )
    errors = len(typed) - correct
    raw_wpm = len(typed) / 5 / elapsed_minutes
    net_wpm = correct / 5 / elapsed_minutes
    accuracy = correct / len(typed) * 100 if typed else 0.0
    return TestResult(raw_wpm, net_wpm, accuracy, correct, errors)


class TypingSpeedTester:
    def __init__(self, root: tk.Tk) -> None:
        self.root = root
        self.root.title("Typing Speed Tester")
        self.root.configure(bg=BACKGROUND)
        self.root.minsize(700, 620)
        self.root.geometry("820x700")

        self.difficulty = tk.StringVar(value="Intermediate")
        self.duration = tk.IntVar(value=60)
        self.time_display = tk.StringVar(value="60s")
        self.wpm_display = tk.StringVar(value="0")
        self.accuracy_display = tk.StringVar(value="0%")
        self.errors_display = tk.StringVar(value="0")
        self.status_display = tk.StringVar(value="Choose your settings, then start.")

        self.reference = ""
        self.started_at = 0.0
        self.deadline = 0.0
        self.timer_id: str | None = None
        self.running = False

        self._configure_styles()
        self._build_interface()
        self.root.bind_all("<MouseWheel>", self._on_mousewheel)

    def _configure_styles(self) -> None:
        style = ttk.Style(self.root)
        style.configure("App.TFrame", background=BACKGROUND)
        style.configure("Card.TFrame", background="#ffffff")
        style.configure(
            "Title.TLabel", background=BACKGROUND, foreground=FOREGROUND,
            font=("Segoe UI", 25, "bold"),
        )
        style.configure(
            "Subtitle.TLabel", background=BACKGROUND, foreground=MUTED,
            font=("Segoe UI", 10),
        )
        style.configure(
            "CardTitle.TLabel", background="#ffffff", foreground=FOREGROUND,
            font=("Segoe UI", 11, "bold"),
        )
        style.configure(
            "Metric.TLabel", background="#ffffff", foreground=ACCENT,
            font=("Segoe UI", 20, "bold"),
        )
        style.configure(
            "MetricName.TLabel", background="#ffffff", foreground=MUTED,
            font=("Segoe UI", 9),
        )
        style.configure(
            "Status.TLabel", background=BACKGROUND, foreground=MUTED,
            font=("Segoe UI", 9),
        )
        style.configure(
            "Primary.TButton", font=("Segoe UI", 10, "bold"), padding=(16, 9),
        )
        style.map(
            "Primary.TButton",
            foreground=[("disabled", "#7d8798"), ("!disabled", "#ffffff")],
            background=[("disabled", "#c5ccda"), ("!disabled", ACCENT)],
        )

    def _build_interface(self) -> None:
        viewport = ttk.Frame(self.root, style="App.TFrame")
        viewport.pack(fill="both", expand=True)
        self.page_canvas = tk.Canvas(
            viewport, bg=BACKGROUND, highlightthickness=0, borderwidth=0
        )
        page_scrollbar = ttk.Scrollbar(
            viewport, orient="vertical", command=self.page_canvas.yview
        )
        self.page_canvas.configure(yscrollcommand=page_scrollbar.set)
        page_scrollbar.pack(side="right", fill="y")
        self.page_canvas.pack(side="left", fill="both", expand=True)

        main = ttk.Frame(self.page_canvas, style="App.TFrame", padding=(30, 24))
        self.page_canvas_window = self.page_canvas.create_window(
            (0, 0), window=main, anchor="nw"
        )
        main.bind("<Configure>", self._update_scroll_region)
        self.page_canvas.bind("<Configure>", self._resize_page_content)

        ttk.Label(main, text="Typing Speed Tester", style="Title.TLabel").pack(anchor="w")
        ttk.Label(
            main,
            text="A focused practice session with live performance feedback.",
            style="Subtitle.TLabel",
        ).pack(anchor="w", pady=(4, 20))

        settings = ttk.Frame(main, style="Card.TFrame", padding=16)
        settings.pack(fill="x", pady=(0, 14))
        ttk.Label(settings, text="Difficulty", style="CardTitle.TLabel").pack(
            side="left", padx=(0, 8)
        )
        difficulty_box = ttk.Combobox(
            settings, textvariable=self.difficulty,
            values=tuple(PASSAGES), state="readonly", width=16,
        )
        difficulty_box.pack(side="left", padx=(0, 22))
        ttk.Label(settings, text="Duration", style="CardTitle.TLabel").pack(
            side="left", padx=(0, 8)
        )
        duration_box = ttk.Combobox(
            settings, textvariable=self.duration,
            values=DURATIONS, state="readonly", width=8,
        )
        duration_box.pack(side="left")
        ttk.Label(settings, text="seconds", style="Subtitle.TLabel").pack(
            side="left", padx=(6, 0)
        )
        self.start_button = ttk.Button(
            settings, text="Start Test", style="Primary.TButton",
            command=self.start_test,
        )
        self.start_button.pack(side="right")

        metrics = ttk.Frame(main, style="App.TFrame")
        metrics.pack(fill="x", pady=(0, 14))
        self._add_metric(metrics, "TIME LEFT", self.time_display)
        self._add_metric(metrics, "NET WPM", self.wpm_display)
        self._add_metric(metrics, "ACCURACY", self.accuracy_display)
        self._add_metric(metrics, "ERRORS", self.errors_display)

        passage_card = ttk.Frame(main, style="Card.TFrame", padding=18)
        passage_card.pack(fill="x", pady=(0, 14))
        ttk.Label(
            passage_card, text="Type this passage", style="CardTitle.TLabel"
        ).pack(anchor="w", pady=(0, 8))
        self.passage_display = tk.Label(
            passage_card,
            text="Your practice passage will appear here when the test starts.",
            bg="#ffffff", fg=FOREGROUND, font=("Segoe UI", 12),
            justify="left", wraplength=700, anchor="w",
        )
        self.passage_display.pack(fill="x")

        typing_card = ttk.Frame(main, style="Card.TFrame", padding=18)
        typing_card.pack(fill="both", expand=True)
        ttk.Label(
            typing_card, text="Your typing", style="CardTitle.TLabel"
        ).pack(anchor="w", pady=(0, 8))
        typing_body = ttk.Frame(typing_card, style="Card.TFrame")
        typing_body.pack(fill="both", expand=True)
        self.typing_area = tk.Text(
            typing_body, height=6, wrap="word", undo=True,
            font=("Consolas", 12), padx=12, pady=10,
            bg="#fbfcff", fg=FOREGROUND, insertbackground=ACCENT,
            relief="solid", borderwidth=1, highlightthickness=0,
        )
        typing_scrollbar = ttk.Scrollbar(
            typing_body, orient="vertical", command=self.typing_area.yview
        )
        self.typing_area.configure(yscrollcommand=typing_scrollbar.set)
        typing_scrollbar.pack(side="right", fill="y")
        self.typing_area.pack(side="left", fill="both", expand=True)
        self.typing_area.configure(state="disabled")
        self.typing_area.bind("<KeyRelease>", self._refresh_metrics)
        self.typing_area.bind("<<Paste>>", self._refresh_metrics)

        footer = ttk.Frame(main, style="App.TFrame")
        footer.pack(fill="x", pady=(12, 0))
        ttk.Label(footer, textvariable=self.status_display, style="Status.TLabel").pack(
            side="left"
        )
        self.finish_button = ttk.Button(
            footer, text="Submit Test", command=self.finish_test, state="disabled"
        )
        self.finish_button.pack(side="right")

    def _update_scroll_region(self, _event: tk.Event) -> None:
        self.page_canvas.configure(scrollregion=self.page_canvas.bbox("all"))

    def _resize_page_content(self, event: tk.Event) -> None:
        self.page_canvas.itemconfigure(self.page_canvas_window, width=event.width)

    def _on_mousewheel(self, event: tk.Event) -> None:
        if event.widget == self.typing_area:
            self.typing_area.yview_scroll(int(-event.delta / 120), "units")
        else:
            self.page_canvas.yview_scroll(int(-event.delta / 120), "units")

    @staticmethod
    def _add_metric(parent: ttk.Frame, title: str, value: tk.StringVar) -> None:
        card = ttk.Frame(parent, style="Card.TFrame", padding=(14, 12))
        card.pack(side="left", fill="x", expand=True, padx=(0, 8))
        ttk.Label(card, textvariable=value, style="Metric.TLabel").pack(anchor="w")
        ttk.Label(card, text=title, style="MetricName.TLabel").pack(anchor="w")

    def start_test(self) -> None:
        if self.timer_id is not None:
            self.root.after_cancel(self.timer_id)
            self.timer_id = None

        level = self.difficulty.get()
        self.reference = random.choice(PASSAGES[level])
        self.passage_display.configure(text=self.reference)
        self.typing_area.configure(state="normal")
        self.typing_area.delete("1.0", "end")
        self.typing_area.focus_set()

        self.started_at = time.monotonic()
        self.deadline = self.started_at + self.duration.get()
        self.running = True
        self.start_button.configure(text="Restart Test")
        self.finish_button.configure(state="normal")
        self.status_display.set("Test in progress — type the passage above.")
        self._update_timer()

    def _update_timer(self) -> None:
        if not self.running:
            return
        self.timer_id = None
        remaining = max(0, self.deadline - time.monotonic())
        self.time_display.set(f"{int(remaining + 0.999)}s")
        self._refresh_metrics()
        if remaining <= 0:
            self.finish_test()
        else:
            self.timer_id = self.root.after(100, self._update_timer)

    def _refresh_metrics(self, _event: tk.Event | None = None) -> None:
        if not self.reference:
            return
        typed = self.typing_area.get("1.0", "end-1c")
        elapsed = time.monotonic() - self.started_at if self.running else 0.0
        result = calculate_results(self.reference, typed, elapsed)
        self.wpm_display.set(f"{result.net_wpm:.0f}")
        self.accuracy_display.set(f"{result.accuracy:.0f}%")
        self.errors_display.set(str(result.errors))
        if _event is not None:
            self.root.after_idle(self._submit_if_complete)

    def _submit_if_complete(self) -> None:
        if (
            self.running
            and self.typing_area.get("1.0", "end-1c") == self.reference
        ):
            self.finish_test()

    def finish_test(self) -> None:
        if not self.running:
            return
        self.running = False
        if self.timer_id is not None:
            self.root.after_cancel(self.timer_id)
            self.timer_id = None

        elapsed = min(time.monotonic() - self.started_at, float(self.duration.get()))
        typed = self.typing_area.get("1.0", "end-1c")
        result = calculate_results(self.reference, typed, elapsed)
        self.typing_area.configure(state="disabled")
        self.finish_button.configure(state="disabled")
        self.time_display.set("0s" if elapsed >= self.duration.get() else f"{elapsed:.1f}s")
        self.wpm_display.set(f"{result.net_wpm:.0f}")
        self.accuracy_display.set(f"{result.accuracy:.0f}%")
        self.errors_display.set(str(result.errors))
        self.status_display.set(
            f"Complete — {result.net_wpm:.1f} net WPM, "
            f"{result.accuracy:.1f}% accuracy, {result.errors} errors."
        )
        self._show_results(result, elapsed)

    def _show_results(self, result: TestResult, elapsed_seconds: float) -> None:
        result_window = tk.Toplevel(self.root)
        result_window.title("Test Results")
        result_window.configure(bg=BACKGROUND)
        result_window.resizable(False, False)
        result_window.transient(self.root)
        result_window.grab_set()

        content = ttk.Frame(result_window, style="App.TFrame", padding=26)
        content.pack(fill="both", expand=True)
        ttk.Label(content, text="Test complete", style="Title.TLabel").pack(
            anchor="w"
        )
        ttk.Label(
            content,
            text=f"Finished in {elapsed_seconds:.1f} seconds.",
            style="Subtitle.TLabel",
        ).pack(anchor="w", pady=(4, 18))

        for label, value in (
            ("Net typing speed", f"{result.net_wpm:.1f} WPM"),
            ("Raw typing speed", f"{result.raw_wpm:.1f} WPM"),
            ("Accuracy", f"{result.accuracy:.1f}%"),
            ("Errors", str(result.errors)),
        ):
            row = ttk.Frame(content, style="Card.TFrame", padding=(14, 10))
            row.pack(fill="x", pady=4)
            ttk.Label(row, text=label, style="CardTitle.TLabel").pack(side="left")
            ttk.Label(row, text=value, style="CardTitle.TLabel").pack(side="right")

        actions = ttk.Frame(content, style="App.TFrame")
        actions.pack(fill="x", pady=(18, 0))
        ttk.Button(
            actions,
            text="Try Again",
            style="Primary.TButton",
            command=lambda: self._restart_from_results(result_window),
        ).pack(side="right")
        ttk.Button(
            actions, text="Close", command=result_window.destroy
        ).pack(side="right", padx=(0, 8))

    def _restart_from_results(self, result_window: tk.Toplevel) -> None:
        result_window.destroy()
        self.start_test()


def main() -> None:
    root = tk.Tk()
    TypingSpeedTester(root)
    root.mainloop()


if __name__ == "__main__":
    main()