"""Secure Exam System Using Hill Cipher - GUI."""
import tkinter as tk
from tkinter import ttk, filedialog, messagebox
from tkinter.scrolledtext import ScrolledText

import hill


class ExamTab(ttk.Frame):
    def __init__(self, parent, encrypting):
        super().__init__(parent, padding=10)
        self.encrypting = encrypting

        key_box = ttk.LabelFrame(self, text="Secret key (3x3)", padding=8)
        key_box.pack(anchor="w")
        self.cells = []
        for i in range(9):
            cell = ttk.Entry(key_box, width=5, justify="center", show="*")
            cell.grid(row=i // 3, column=i % 3, padx=2, pady=2)
            self.cells.append(cell)

        self.input = self.text_area("Exam questions" if encrypting else "Encrypted exam")
        buttons = ttk.Frame(self)
        buttons.pack(fill="x", pady=6)
        for label, command in (
            ("Open file", self.open_file),
            ("Encrypt" if encrypting else "Decrypt", self.run),
            ("Save result", self.save_file),
            ("Clear", self.clear),
        ):
            ttk.Button(buttons, text=label, command=command).pack(side="left", padx=3)
        self.output = self.text_area("Encrypted result" if encrypting else "Original questions")

    def text_area(self, title):
        ttk.Label(self, text=title).pack(anchor="w", pady=(6, 2))
        area = ScrolledText(self, height=8, wrap="word")
        area.pack(fill="both", expand=True)
        return area

    def run(self):
        text = self.input.get("1.0", "end-1c")
        self.output.delete("1.0", "end")
        try:
            if not text.strip():
                raise ValueError("Input is empty.")
            key = hill.parse_key([c.get() for c in self.cells])
            action = hill.encrypt if self.encrypting else hill.decrypt
            self.output.insert("1.0", action(text, key))
        except ValueError as error:
            messagebox.showerror("Error", str(error))

    def open_file(self):
        path = filedialog.askopenfilename(filetypes=[("Text files", "*.txt")])
        if not path:
            return
        try:
            with open(path, encoding="utf-8-sig") as file:
                content = file.read()
        except (OSError, UnicodeError) as error:
            messagebox.showerror("Error", str(error))
            return
        self.input.delete("1.0", "end")
        self.input.insert("1.0", content)

    def save_file(self):
        result = self.output.get("1.0", "end-1c")
        if not result:
            messagebox.showwarning("Warning", "Nothing to save.")
            return
        path = filedialog.asksaveasfilename(defaultextension=".txt",
                                            filetypes=[("Text files", "*.txt")])
        if path:
            try:
                with open(path, "w", encoding="utf-8") as file:
                    file.write(result)
            except OSError as error:
                messagebox.showerror("Error", str(error))

    def clear(self):
        for cell in self.cells:
            cell.delete(0, "end")
        self.input.delete("1.0", "end")
        self.output.delete("1.0", "end")


def main():
    root = tk.Tk()
    root.title("Secure Exam System - Hill Cipher")
    root.geometry("700x650")
    tabs = ttk.Notebook(root)
    tabs.add(ExamTab(tabs, True), text="Doctor (Encrypt)")
    tabs.add(ExamTab(tabs, False), text="Authorized person (Decrypt)")
    tabs.pack(fill="both", expand=True)
    root.mainloop()


if __name__ == "__main__":
    main()
