import tkinter as tk
from tkinter import messagebox
from service.shopservice import ShopService

class ViewItemById:

    def __init__(self, root):

        self.root = root
        self.root.title("Search Item By ID")
        self.root.geometry("500x400")

        tk.Label(root, text="Enter Product ID").pack(pady=10)

        self.entry = tk.Entry(root)
        self.entry.pack(pady=5)

        tk.Button(root, text="Search", command=self.searchitem).pack(pady=10)

        self.output = tk.Label(root, text="", font=("Arial", 12))
        self.output.pack(pady=20)

    def searchitem(self):

        try:
            pid = int(self.entry.get())

            service = ShopService()
            shop = service.displaybyid(pid)

            if shop:

                self.output.config(text=f"""
Product ID: {shop.pid}
Name: {shop.name}
Brand: {shop.brand}
Cost Price: {shop.costprice}
Selling Price: {shop.sellprice}
Quantity: {shop.quantity}
Location: {shop.location}
""")
            else:
                messagebox.showinfo("Result", "Product Not Found")

        except ValueError:
            messagebox.showerror("Error", "Please enter a valid ID")