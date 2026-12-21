
import tkinter as tk
from tkinter import messagebox

from service.salesservice import SalesService
from view.tablewindow import TableWindow


class ViewSales:

    def __init__(self, root):

        service = SalesService()

        sales = service.displaysales()

        if not sales:
            messagebox.showinfo(
                "Information",
                "No Sales Records Found"
            )
            root.destroy()
            return

        TableWindow(
            root,
            "Sales History",
            ("Sale ID", "Customer Name",
             "Sale Date", "Total Amount"),
            sales
        )
