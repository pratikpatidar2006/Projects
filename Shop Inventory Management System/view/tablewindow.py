
import tkinter as tk
from tkinter import ttk


class TableWindow:

    def __init__(self, root, title, columns, rows):

        self.root = root
        self.root.title(title)
        self.root.geometry("1000x500")

        heading = tk.Label(
            root,
            text=title,
            font=("Arial", 18, "bold")
        )
        heading.pack(pady=15)

        frame = tk.Frame(root)
        frame.pack(fill="both", expand=True, padx=15, pady=10)

        self.table = ttk.Treeview(
            frame,
            columns=columns,
            show="headings"
        )

        for col in columns:
            self.table.heading(col, text=col)
            self.table.column(col, width=130, anchor="center")

        scrollbar = ttk.Scrollbar(
            frame,
            orient="vertical",
            command=self.table.yview
        )

        self.table.configure(yscrollcommand=scrollbar.set)

        self.table.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")

        for row in rows:
            self.table.insert("", "end", values=row)
