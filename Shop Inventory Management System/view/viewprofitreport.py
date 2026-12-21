
import tkinter as tk
from tkinter import messagebox

from service.salesservice import SalesService


class ViewProfitReport:

    def __init__(self, root):

        service = SalesService()

        result = service.profitreport()

        total_sales = result[0]
        total_cost = result[1]
        total_profit = result[2]

        messagebox.showinfo(
            "Profit Report",
            f"Total Sales: Rs. {total_sales}\n"
            f"Total Cost: Rs. {total_cost}\n"
            f"Total Profit: Rs. {total_profit}"
        )

        root.destroy()
