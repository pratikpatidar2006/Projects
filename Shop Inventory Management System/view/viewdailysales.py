
import tkinter as tk
from tkinter import simpledialog, messagebox

from service.salesservice import SalesService


class ViewDailySales:

    def __init__(self, root):

        service = SalesService()

        sale_date = simpledialog.askstring(
            "Daily Sales",
            "Enter Date (YYYY-MM-DD):",
            parent=root
        )

        if not sale_date:
            root.destroy()
            return

        result = service.dailysales(sale_date)

        count = result[0]
        amount = result[1]

        messagebox.showinfo(
            "Daily Sales Report",
            f"Date: {sale_date}\n"
            f"Total Bills: {count}\n"
            f"Total Sales: Rs. {amount}"
        )

        root.destroy()
