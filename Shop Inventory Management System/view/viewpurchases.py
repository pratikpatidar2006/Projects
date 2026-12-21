
import tkinter as tk
from tkinter import messagebox

from service.shopservice import PurchaseService
from view.tablewindow import TableWindow


class ViewPurchases:

    def __init__(self, root):

        service = PurchaseService()

        purchases = service.displaypurchases()

        if not purchases:
            messagebox.showinfo(
                "Information",
                "No Purchase Records Found"
            )
            root.destroy()
            return

        TableWindow(
            root,
            "Purchase History",
            ("Purchase ID", "Supplier Name",
             "Purchase Date", "Total Amount"),
            purchases
        )
