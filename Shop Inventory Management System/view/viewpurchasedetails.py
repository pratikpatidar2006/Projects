
import tkinter as tk
from tkinter import simpledialog, messagebox

from service.shopservice import PurchaseService
from view.tablewindow import TableWindow


class ViewPurchaseDetails:

    def __init__(self, root):

        service = PurchaseService()

        purchase_id = simpledialog.askinteger(
            "Purchase Details",
            "Enter Purchase ID:",
            parent=root,
            minvalue=1
        )

        if purchase_id is None:
            root.destroy()
            return

        details = service.purchasedetails(purchase_id)

        if not details:
            messagebox.showinfo(
                "Information",
                "No Purchase Details Found"
            )
            root.destroy()
            return

        TableWindow(
            root,
            "Purchase Details",
            ("Detail ID", "Product ID", "Product Name",
             "Quantity", "Purchase Price", "Subtotal"),
            details
        )
