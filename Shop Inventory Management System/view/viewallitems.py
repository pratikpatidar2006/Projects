import tkinter as tk
from tkinter import ttk
from service.shopservice import ShopService

class ViewAllItems:

    def __init__(self, root):

        self.root = root
        self.root.title("Display All Items")
        self.root.geometry("1000x500")

        columns = (
            "pid", "name", "brand",
            "costprice", "sellprice",
            "quantity", "location"
        )

        self.tree = ttk.Treeview(
            self.root,
            columns=columns,
            show="headings"
        )

        for col in columns:
            self.tree.heading(col, text=col.upper())
            self.tree.column(col, width=130)

        self.tree.pack(fill="both", expand=True)

        self.displayitems()

    def displayitems(self):

        service = ShopService()

        shops = service.displayitems()

        for shop in shops:

            self.tree.insert("", "end", values=(
                shop.pid,
                shop.name,
                shop.brand,
                shop.costprice,
                shop.sellprice,
                shop.quantity,
                shop.location
            ))