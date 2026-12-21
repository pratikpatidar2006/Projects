
import tkinter as tk
from tkinter import simpledialog, messagebox

from service.shopservice import ShopService
from view.tablewindow import TableWindow


class ViewExpiry:

    def __init__(self, root):

        self.service = ShopService()

        exp_date = simpledialog.askstring(
            "Expiry Check",
            "Enter date (YYYY-MM-DD):",
            parent=root
        )

        if not exp_date:
            root.destroy()
            return

        shops = self.service.checkexpiry(exp_date)

        rows = []

        for s in shops:
            rows.append((
                s.pid, s.name, s.brand,
                s.costprice, s.sellprice,
                s.quantity, s.location
            ))

        if not rows:
            messagebox.showinfo("Information", "No Expired Items Found")
            root.destroy()
            return

        TableWindow(
            root,
            "Expiry Items",
            ("ID", "Name", "Brand", "Cost Price",
             "Selling Price", "Quantity", "Location"),
            rows
        )
