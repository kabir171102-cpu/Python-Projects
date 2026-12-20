import os
import tkinter as tk
from tkinter import filedialog, messagebox, ttk

from pypdf import PdfWriter


class PDFMergerGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("PDF Merger")
        self.root.geometry("700x500")
        self.root.minsize(600, 400)

        self.pdf_files = []

        title_label = ttk.Label(
            root,
            text="PDF Merger",
            font=("Segoe UI", 20, "bold"),
        )
        title_label.pack(pady=(15, 10))

        list_frame = ttk.Frame(root)
        list_frame.pack(fill="both", expand=True, padx=20)

        self.pdf_list = tk.Listbox(
            list_frame,
            selectmode="extended",
            font=("Segoe UI", 10),
        )
        self.pdf_list.pack(side="left", fill="both", expand=True)

        scrollbar = ttk.Scrollbar(
            list_frame,
            orient="vertical",
            command=self.pdf_list.yview,
        )
        scrollbar.pack(side="right", fill="y")
        self.pdf_list.configure(yscrollcommand=scrollbar.set)

        button_frame = ttk.Frame(root)
        button_frame.pack(pady=12)

        ttk.Button(button_frame, text="Add PDFs", command=self.add_pdfs).grid(
            row=0, column=0, padx=5
        )
        ttk.Button(button_frame, text="Remove", command=self.remove_selected).grid(
            row=0, column=1, padx=5
        )
        ttk.Button(button_frame, text="Move Up", command=self.move_up).grid(
            row=0, column=2, padx=5
        )
        ttk.Button(button_frame, text="Move Down", command=self.move_down).grid(
            row=0, column=3, padx=5
        )
        ttk.Button(button_frame, text="Clear", command=self.clear_list).grid(
            row=0, column=4, padx=5
        )

        self.status_label = ttk.Label(root, text="No PDF files selected")
        self.status_label.pack(pady=(0, 5))

        ttk.Button(root, text="Merge PDFs", command=self.merge_pdfs).pack(pady=(5, 15))

    def refresh_list(self):
        self.pdf_list.delete(0, tk.END)
        for index, pdf_path in enumerate(self.pdf_files, start=1):
            self.pdf_list.insert(
                tk.END,
                f"{index}. {os.path.basename(pdf_path)}",
            )
        self.status_label.config(
            text=f"{len(self.pdf_files)} PDF file(s) selected"
        )

    def add_pdfs(self):
        paths = filedialog.askopenfilenames(
            title="Select PDF files",
            filetypes=[("PDF files", "*.pdf"), ("All files", "*.*")],
        )

        for path in paths:
            if path not in self.pdf_files:
                self.pdf_files.append(path)

        self.refresh_list()

    def remove_selected(self):
        selected_indices = list(self.pdf_list.curselection())
        for index in reversed(selected_indices):
            del self.pdf_files[index]
        self.refresh_list()

    def move_up(self):
        selected_indices = list(self.pdf_list.curselection())
        for index in selected_indices:
            if index > 0:
                self.pdf_files[index - 1], self.pdf_files[index] = (
                    self.pdf_files[index],
                    self.pdf_files[index - 1],
                )
        self.refresh_list()
        for index in selected_indices:
            if index > 0:
                self.pdf_list.selection_set(index - 1)

    def move_down(self):
        selected_indices = list(self.pdf_list.curselection())
        for index in reversed(selected_indices):
            if index < len(self.pdf_files) - 1:
                self.pdf_files[index], self.pdf_files[index + 1] = (
                    self.pdf_files[index + 1],
                    self.pdf_files[index],
                )
        self.refresh_list()
        for index in selected_indices:
            if index < len(self.pdf_files) - 1:
                self.pdf_list.selection_set(index + 1)

    def clear_list(self):
        self.pdf_files.clear()
        self.refresh_list()
        self.status_label.config(text="No PDF files selected")

    def merge_pdfs(self):
        if not self.pdf_files:
            messagebox.showwarning("No PDFs", "Please select at least one PDF file.")
            return

        output_path = filedialog.asksaveasfilename(
            title="Save merged PDF",
            defaultextension=".pdf",
            initialfile="merged.pdf",
            filetypes=[("PDF files", "*.pdf")],
        )
        if not output_path:
            return

        merger = PdfWriter()
        try:
            for pdf_path in self.pdf_files:
                merger.append(pdf_path)

            merger.write(output_path)
            messagebox.showinfo(
                "Merge complete",
                f"Merged PDF saved to:\n{output_path}",
            )
            self.status_label.config(text=f"Saved: {output_path}")
        except Exception as exc:
            messagebox.showerror("Merge failed", str(exc))
        finally:
            merger.close()


if __name__ == "__main__":
    root = tk.Tk()
    app = PDFMergerGUI(root)
    root.mainloop()
