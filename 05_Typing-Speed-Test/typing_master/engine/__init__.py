"""Tkinter-independent typing comparison and scoring."""

from .comparison import ComparisonResult, compare_text
from .metrics import MetricsResult, calculate_metrics
from .session import SessionState, TypingSession

__all__ = [
    "ComparisonResult",
    "MetricsResult",
    "SessionState",
    "TypingSession",
    "calculate_metrics",
    "compare_text",
]
