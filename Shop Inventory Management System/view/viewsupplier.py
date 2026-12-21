import tkinter as tk
from tkinter import simpledialog, messagebox

from service.shopservice import ShopService
from view.tablewindow import TableWindow


class ViewSupplier:

    def __init__(self, root, search=False):

        self.root = root
        self.service = ShopService()

        if search:
            sid = simpledialog.askinteger(
                "Search Supplier",
                "Enter Supplier ID:",
                parent=root,
                minvalue=1
            )

            if sid is None:
                root.destroy()
                return

            suppliers = self.service.searchsupplier(sid)
            title = "Search Supplier Result"
        else:
            suppliers = self.service.displaysupplier()
            title = "All Suppliers"

        rows = []
        for s in suppliers:
            rows.append((
                s.sid,
                s.name,
                s.contact,
                s.email,
                s.company,
                s.address
            ))

        if not rows:
            messagebox.showinfo("Information", "No Supplier Found")
            root.destroy()
            return

        TableWindow(
            root,
            title,
            ("ID", "Name", "Contact", "Email", "Company", "Address"),
            rows
        )
