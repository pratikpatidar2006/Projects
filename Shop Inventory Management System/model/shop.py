
class Shop:

    def __init__(self, pid, name, brand, costprice,
                 sellprice, quantity, location, exp_date=None):

        self.pid = pid
        self.name = name
        self.brand = brand
        self.costprice = costprice
        self.sellprice = sellprice
        self.quantity = quantity
        self.location = location
        self.exp_date = exp_date
