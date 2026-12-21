
from database.connection import Database
from decimal import Decimal


class SalesDao:

    def addsale(self, customer_name, sale_date, items):

        if not items:
            raise Exception("Please add at least one product")

        db = Database()
        connection = db.connect()
        cursor = connection.cursor()

        try:

            total_amount = Decimal("0.00")

            # Calculate total bill amount
            for item in items:

                if item.quantity <= 0:
                    raise Exception("Quantity must be greater than zero")

                if item.selling_price < 0:
                    raise Exception("Invalid selling price")

                total_amount += (
                    Decimal(str(item.selling_price)) * item.quantity
                )

            # Insert sales master
            query = """
            INSERT INTO sales
            (customer_name, sale_date, total_amount)
            VALUES (%s, %s, %s)
            """

            cursor.execute(
                query,
                (customer_name, sale_date, total_amount)
            )

            sale_id = cursor.lastrowid

            # Process multiple products
            for item in items:

                # Lock product row during stock checking
                query = """
                SELECT quantity, costprice
                FROM itemlist
                WHERE pid = %s
                FOR UPDATE
                """

                cursor.execute(query, (item.pid,))
                product = cursor.fetchone()

                if product is None:
                    raise Exception(
                        f"Product ID {item.pid} not found"
                    )

                available_quantity = product[0]
                cost_price = Decimal(str(product[1]))

                if available_quantity < item.quantity:
                    raise Exception(
                        f"Insufficient stock for Product ID {item.pid}. "
                        f"Available: {available_quantity}"
                    )

                selling_price = Decimal(str(item.selling_price))
                subtotal = selling_price * item.quantity

                # Insert sales details
                query = """
                INSERT INTO sales_details
                (sale_id, pid, quantity, selling_price,
                 cost_price, subtotal)
                VALUES (%s, %s, %s, %s, %s, %s)
                """

                values = (
                    sale_id,
                    item.pid,
                    item.quantity,
                    selling_price,
                    cost_price,
                    subtotal
                )

                cursor.execute(query, values)

                # Deduct stock
                query = """
                UPDATE itemlist
                SET quantity = quantity - %s
                WHERE pid = %s AND quantity >= %s
                """

                cursor.execute(
                    query,
                    (item.quantity, item.pid, item.quantity)
                )

                if cursor.rowcount != 1:
                    raise Exception("Stock update failed")

            connection.commit()

            return sale_id

        except Exception:
            connection.rollback()
            raise

        finally:
            cursor.close()
            connection.close()

    # Display all sales
    def displaysales(self):

        db = Database()
        connection = db.connect()
        cursor = connection.cursor()

        query = """
        SELECT sale_id, customer_name,
               sale_date, total_amount
        FROM sales
        ORDER BY sale_id DESC
        """

        cursor.execute(query)
        rows = cursor.fetchall()

        cursor.close()
        connection.close()

        return rows

    # Search sale by ID
    def searchsale(self, sale_id):

        db = Database()
        connection = db.connect()
        cursor = connection.cursor()

        query = """
        SELECT sale_id, customer_name,
               sale_date, total_amount
        FROM sales
        WHERE sale_id = %s
        """

        cursor.execute(query, (sale_id,))
        rows = cursor.fetchall()

        cursor.close()
        connection.close()

        return rows

    # Display individual bill details
    def saledetails(self, sale_id):

        db = Database()
        connection = db.connect()
        cursor = connection.cursor()

        query = """
        SELECT sd.detail_id, sd.pid, i.name,
               sd.quantity, sd.selling_price,
               sd.subtotal
        FROM sales_details sd
        JOIN itemlist i ON sd.pid = i.pid
        WHERE sd.sale_id = %s
        """

        cursor.execute(query, (sale_id,))
        rows = cursor.fetchall()

        cursor.close()
        connection.close()

        return rows

    # Daily sales report
    def dailysales(self, sale_date):

        db = Database()
        connection = db.connect()
        cursor = connection.cursor()

        query = """
        SELECT COUNT(*), COALESCE(SUM(total_amount), 0)
        FROM sales
        WHERE sale_date = %s
        """

        cursor.execute(query, (sale_date,))
        result = cursor.fetchone()

        cursor.close()
        connection.close()

        return result

    # Profit report
    def profitreport(self):

        db = Database()
        connection = db.connect()
        cursor = connection.cursor()

        query = """
        SELECT
            COALESCE(SUM(subtotal), 0),
            COALESCE(SUM(quantity * cost_price), 0),
            COALESCE(SUM(subtotal - quantity * cost_price), 0)
        FROM sales_details
        """

        cursor.execute(query)
        result = cursor.fetchone()

        cursor.close()
        connection.close()

        return result
