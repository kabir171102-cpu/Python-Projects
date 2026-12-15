"""Tkinter-independent typing comparison and scoring."""

from .comparison import ComparisonResult, compare_text
from .metrics import MetricsResult, calculate_metrics

__all__ = [
    "ComparisonResult",
    "MetricsResult",
    "calculate_metrics",
    "compare_text",
]
