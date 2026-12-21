
import tkinter as tk
from tkinter import messagebox
from service.shopservice import ShopService

class ViewItemByName:

    def __init__(self, root):

        self.root = root

        tk.Label(root, text="Enter Product Name").pack()

        self.entry = tk.Entry(root)
        self.entry.pack()

        tk.Button(root, text="Search", command=self.search).pack()

        self.output = tk.Label(root, text="", justify="left")
        self.output.pack()

    def search(self):

        name = self.entry.get().strip()

        if not name:
            messagebox.showerror("Error", "Please enter product name")
            return

        service = ShopService()
        shops = service.getbyName(name)

        if shops:

            result = ""

            for shop in shops:
                result += f"""
Product ID: {shop.pid}
Name: {shop.name}
Brand: {shop.brand}
Cost Price: {shop.costprice}
Selling Price: {shop.sellprice}
Quantity: {shop.quantity}
Location: {shop.location}
-------------------------
"""

            self.output.config(text=result)

        else:
            self.output.config(text="")
            messagebox.showinfo("Result", "Product Not Found")
