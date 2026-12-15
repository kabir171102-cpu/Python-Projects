"""Launch the Typing Speed Tester desktop application."""

import tkinter as tk

from typing_master.ui import TypingMasterApp


def main() -> None:
    root = tk.Tk()
    TypingMasterApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()
