from datetime import date
import tkinter as tk

from model.shop import Shop
from model.supplier import Supplier
from model.purchase import PurchaseDetail
from model.sales import SalesDetail
from service.shopservice import ShopService, PurchaseService
from service.salesservice import SalesService
from view.viewallitems import ViewAllItems
from view.viewitembyid import ViewItemById
from view.viewitembyname import ViewItemByName
from view.viewlowstock import ViewLowStock
from view.viewexpiry import ViewExpiry
from view.viewsupplier import ViewSupplier
from view.viewpurchases import ViewPurchases
from view.viewpurchasedetails import ViewPurchaseDetails
from view.viewsales import ViewSales
from view.viewsaledetails import ViewSaleDetails
from view.viewdailysales import ViewDailySales
from view.viewprofitreport import ViewProfitReport



def item_menu(service):
    while True:
        print("\n---------- ITEM MANAGEMENT ----------")
        print("1. Add Item")
        print("2. Display All Items")
        print("3. Search Item By ID")
        print("4. Search Item By Name")
        print("5. Update Item")
        print("6. Delete Item")
        print("7. Add Stock")
        print("8. Low Stock")
        print("9. Check Expiry")
        print("0. Back to Main Menu")

        choice = input("Enter your choice: ").strip()

        if choice == "1":
            pid = int(input("Enter product ID: "))
            name = input("Enter product name: ").strip()
            brand = input("Enter product brand: ").strip()
            cp = int(input("Enter cost price: "))
            sp = float(input("Enter selling price: "))
            qnt = int(input("Enter quantity in kg: "))
            location = input("Enter location: ").strip()
            exp_date = input("Enter expiry date (YYYY-MM-DD, optional): ").strip() or None
            shop = Shop(pid, name, brand, cp, sp, qnt, location, exp_date)
            service.additem(shop)

        elif choice == "2":
            root = tk.Tk()
            ViewAllItems(root)
            root.mainloop()

        elif choice == "3":
            root = tk.Tk()
            ViewItemById(root)
            root.mainloop()

        elif choice == "4":
            root = tk.Tk()
            ViewItemByName(root)
            root.mainloop()

        elif choice == "5":
            pid = int(input("Enter product ID: "))
            name = input("Enter product name: ").strip()
            brand = input("Enter product brand: ").strip()
            cp = float(input("Enter cost price: "))
            sp = float(input("Enter selling price: "))
            exp_date = input("Enter expiry Date (YYYY-MM-DD, optional): ").strip() or None
            location = input("Enter location: ").strip()
            updated = service.updateitem(pid, name, brand, cp, sp, location, exp_date)
            if updated:
                print("Item Updated Successfully!")
            else:
                print("Item Not Found!")

        elif choice == "6":
            pid = int(input("Enter product ID: "))
            deleted = service.deleteitem(pid)
            if deleted:
                print("Item Deleted Successfully!")
            else:
                print("Item Not Found!")

        elif choice == "7":
            pid = int(input("Enter Product ID: "))
            quantity = int(input("Enter quantity to add: "))
            if quantity <= 0:
                print("Quantity must be greater than 0.")
            else:
                updated = service.addstock(pid, quantity)
                if updated:
                    print("Stock Updated Successfully!")
                else:
                    print("Product Not Found!")

        elif choice == "8":
            root = tk.Tk()
            ViewLowStock(root)
            root.mainloop()

        elif choice == "9":
            root = tk.Tk()
            ViewExpiry(root)
            root.mainloop()

        elif choice == "0":
            break

        else:
            print("Invalid Choice!")


def supplier_menu(service):
    while True:
        print("\n---------- SUPPLIER MANAGEMENT ----------")
        print("1. Add Supplier")
        print("2. Update Supplier")
        print("3. Delete Supplier")
        print("4. Search Supplier")
        print("5. Display Supplier")
        print("0. Back to Main Menu")

        choice = input("Enter your choice: ").strip()

        if choice == "1":
            name = input("Enter supplier name: ").strip()
            contact = input("Enter contact number: ").strip()
            email = input("Enter email: ").strip()
            company = input("Enter company: ").strip()
            address = input("Enter address: ").strip()
            supplier = Supplier(0, name, contact, email, company, address)
            service.addsupplier(supplier)

        elif choice == "2":
            sid = int(input("Enter supplier ID to update: "))
            name = input("Enter supplier name: ").strip()
            contact = input("Enter contact number: ").strip()
            email = input("Enter email: ").strip()
            company = input("Enter company: ").strip()
            address = input("Enter address: ").strip()
            updated = service.modifysupplier(sid, name, contact, email, company, address)
            if not updated:
                print("Supplier Not Found!")

        elif choice == "3":
            sid = int(input("Enter supplier ID: "))
            deleted = service.deletesupplier(sid)
            if not deleted:
                print("Supplier Not Found!")

        elif choice == "4":
            root = tk.Tk()
            ViewSupplier(root, search=True)
            root.mainloop()

        elif choice == "5":
            root = tk.Tk()
            ViewSupplier(root)
            root.mainloop()

        elif choice == "0":
            break

        else:
            print("Invalid Choice!")


def purchase_menu(service, purchase_service):
    while True:
        print("\n---------- PURCHASE MANAGEMENT ----------")
        print("1. Add Purchase")
        print("2. Display Purchase History")
        print("3. Search Purchase")
        print("4. View Purchase Details")
        print("0. Back to Main Menu")

        choice = input("Enter your choice: ").strip()

        if choice == "1":
            sid = int(input("Enter Supplier ID: "))
            if not service.searchsupplier(sid):
                print("Supplier ID not found!")
                continue

            purchase_date = input(f"Enter Purchase Date (YYYY-MM-DD) [{date.today()}]: ").strip()
            if not purchase_date:
                purchase_date = str(date.today())

            items = []
            while True:
                pid = int(input("Enter Product ID: "))
                product = service.displaybyid(pid)
                if product is None:
                    print(f"Product ID {pid} not found!")
                    continue

                print(f"Selected: {product.name} | Current Stock: {product.quantity}")
                quantity = int(input("Enter Purchase Quantity: "))
                if quantity <= 0:
                    print("Quantity must be greater than 0.")
                    continue

                price = float(input("Enter Purchase Price: "))
                detail = PurchaseDetail(pid, quantity, price)
                items.append(detail)

                choice_more = input("Add another product? (yes/no): ").strip().lower()
                if choice_more != "yes":
                    break

            purchase_id = purchase_service.addpurchase(sid, purchase_date, items)
            print("Purchase ID:", purchase_id)

        elif choice == "2":
            root = tk.Tk()
            ViewPurchases(root)
            root.mainloop()

        elif choice == "3":
            purchase_id = int(input("Enter Purchase ID: "))
            purchases = purchase_service.searchpurchase(purchase_id)
            if purchases:
                for p in purchases:
                    print("--------------------------------")
                    print("Purchase ID:", p[0])
                    print("Supplier:", p[1])
                    print("Date:", p[2])
                    print("Total Amount:", p[3])
                    print("--------------------------------")
            else:
                print("Purchase Not Found")

        elif choice == "4":
            root = tk.Tk()
            ViewPurchaseDetails(root)
            root.mainloop()

        elif choice == "0":
            break

        else:
            print("Invalid Choice!")


def sales_menu(service, sales_service):
    while True:
        print("\n---------- SALES MANAGEMENT ----------")
        print("1. Generate Customer Bill")
        print("2. Display Sales History")
        print("3. Search Sale By ID")
        print("4. View Bill Details")
        print("5. Daily Sales Report")
        print("6. Profit Report")
        print("0. Back to Main Menu")

        choice = input("Enter your choice: ").strip()

        if choice == "1":
            customer_name = input("Enter Customer Name: ").strip()
            if not customer_name:
                print("Customer Name cannot be empty.")
                continue

            sale_date = input(f"Enter Sale Date (YYYY-MM-DD) [{date.today()}]: ").strip()
            if not sale_date:
                sale_date = str(date.today())

            items = []
            reserved_qty = {}
            while True:
                pid = int(input("Enter Product ID (0 to finish): "))
                if pid == 0:
                    break

                product = service.displaybyid(pid)
                if product is None:
                    print(f"Product ID {pid} not found!")
                    continue

                available = product.quantity - reserved_qty.get(pid, 0)
                print(
                    f"Selected: {product.name} | Default Price: {product.sellprice} | "
                    f"Available Stock: {available}"
                )
                if available <= 0:
                    print("Product is out of stock!")
                    continue

                quantity = int(input("Enter Quantity: "))
                if quantity <= 0:
                    print("Quantity must be greater than 0.")
                    continue
                if quantity > available:
                    print(f"Insufficient stock! Available: {available}")
                    continue

                price_input = input(f"Enter Selling Price [{product.sellprice}]: ").strip()
                if not price_input:
                    price = float(product.sellprice)
                elif price_input.replace(".", "", 1).isdigit():
                    price = float(price_input)
                else:
                    print("Invalid price, using default selling price.")
                    price = float(product.sellprice)

                detail = SalesDetail(pid, quantity, price)
                items.append(detail)
                reserved_qty[pid] = reserved_qty.get(pid, 0) + quantity

                more = input("Add More Products? (yes/no): ").strip().lower()
                if more != "yes":
                    break

            if not items:
                print("No products added. Bill cancelled.")
                continue

            sale_id = sales_service.addsale(customer_name, sale_date, items)

            print("\n========== CUSTOMER BILL ==========")
            print("Bill ID:", sale_id)
            print("Customer:", customer_name)
            print("Date:", sale_date)

            details = sales_service.saledetails(sale_id)
            total = 0
            print("-----------------------------------")
            for d in details:
                print("Product:", d[2])
                print("Quantity:", d[3])
                print("Price:", d[4])
                print("Subtotal:", d[5])
                total += d[5]
                print("-----------------------------------")
            print("TOTAL AMOUNT:", total)
            print("===================================")

        elif choice == "2":
            root = tk.Tk()
            ViewSales(root)
            root.mainloop()

        elif choice == "3":
            sale_id = int(input("Enter Sale ID: "))
            sales = sales_service.searchsale(sale_id)
            if sales:
                for s in sales:
                    print("--------------------------------")
                    print("Sale ID:", s[0])
                    print("Customer:", s[1])
                    print("Date:", s[2])
                    print("Total Amount:", s[3])
                    print("--------------------------------")
            else:
                print("Sale Not Found")

        elif choice == "4":
            root = tk.Tk()
            ViewSaleDetails(root)
            root.mainloop()

        elif choice == "5":
            root = tk.Tk()
            ViewDailySales(root)
            root.mainloop()

        elif choice == "6":
            root = tk.Tk()
            ViewProfitReport(root)
            root.mainloop()

        elif choice == "0":
            break

        else:
            print("Invalid Choice!")


def main():
    service = ShopService()
    purchase_service = PurchaseService()
    sales_service = SalesService()

    print("welcome to our Platform:")

    while True:
        print("\n========== MAIN MENU ==========")
        print("1. Item Management")
        print("2. Supplier Management")
        print("3. Purchase Management")
        print("4. Sales Management")
        print("0. Exit")

        choice = input("Enter your choice: ").strip()

        if choice == "1":
            item_menu(service)
        elif choice == "2":
            supplier_menu(service)
        elif choice == "3":
            purchase_menu(service, purchase_service)
        elif choice == "4":
            sales_menu(service, sales_service)
        elif choice == "0":
            print("Thank You For Using Our System!")
            break
        else:
            print("Invalid Choice!")


if __name__ == "__main__":
    main()
