
class Purchase:

    def __init__(self, purchase_id, sid, purchase_date, total_amount):
        self.purchase_id = purchase_id
        self.sid = sid
        self.purchase_date = purchase_date
        self.total_amount = total_amount


class PurchaseDetail:

    def __init__(self, pid, quantity, purchase_price):
        self.pid = pid
        self.quantity = quantity
        self.purchase_price = purchase_price
        self.subtotal = quantity * purchase_price
