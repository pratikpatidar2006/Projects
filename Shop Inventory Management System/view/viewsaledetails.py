
import tkinter as tk
from tkinter import simpledialog, messagebox

from service.salesservice import SalesService
from view.tablewindow import TableWindow


class ViewSaleDetails:

    def __init__(self, root):

        service = SalesService()

        sale_id = simpledialog.askinteger(
            "Bill Details",
            "Enter Sale ID:",
            parent=root,
            minvalue=1
        )

        if sale_id is None:
            root.destroy()
            return

        details = service.saledetails(sale_id)

        if not details:
            messagebox.showinfo(
                "Information",
                "No Bill Details Found"
            )
            root.destroy()
            return

        TableWindow(
            root,
            "Customer Bill Details",
            ("Detail ID", "Product ID", "Product Name",
             "Quantity", "Selling Price", "Subtotal"),
            details
        )
