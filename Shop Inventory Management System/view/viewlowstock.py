
import tkinter as tk
from tkinter import simpledialog, messagebox

from service.shopservice import ShopService
from view.tablewindow import TableWindow


class ViewLowStock:

    def __init__(self, root):

        self.root = root
        self.service = ShopService()

        quantity = simpledialog.askinteger(
            "Low Stock",
            "Enter stock limit:",
            parent=root,
            minvalue=0
        )

        if quantity is None:
            root.destroy()
            return

        shops = self.service.lowstock(quantity)

        rows = []

        for s in shops:
            rows.append((
                s.pid, s.name, s.brand,
                s.costprice, s.sellprice,
                s.quantity, s.location
            ))

        if not rows:
            messagebox.showinfo("Information", "No Low Stock Items Found")
            root.destroy()
            return

        TableWindow(
            root,
            "Low Stock Items",
            ("ID", "Name", "Brand", "Cost Price",
             "Selling Price", "Quantity", "Location"),
            rows
        )
