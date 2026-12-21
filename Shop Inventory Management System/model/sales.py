
class Sales:

    def __init__(self, sale_id, customer_name,
                 sale_date, total_amount):

        self.sale_id = sale_id
        self.customer_name = customer_name
        self.sale_date = sale_date
        self.total_amount = total_amount


class SalesDetail:

    def __init__(self, pid, quantity, selling_price):

        self.pid = pid
        self.quantity = quantity
        self.selling_price = selling_price
        self.subtotal = quantity * selling_price
