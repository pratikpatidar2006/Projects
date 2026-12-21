from dao.salesdao import SalesDao


class SalesService:

    def addsale(self, customer_name, sale_date, items):
        dao = SalesDao()
        sale_id = dao.addsale(customer_name, sale_date, items)
        print("Bill Generated Successfully!")
        return sale_id

    def displaysales(self):
        dao = SalesDao()
        return dao.displaysales()

    def searchsale(self, sale_id):
        dao = SalesDao()
        return dao.searchsale(sale_id)

    def saledetails(self, sale_id):
        dao = SalesDao()
        return dao.saledetails(sale_id)

    def dailysales(self, sale_date):
        dao = SalesDao()
        return dao.dailysales(sale_date)

    def profitreport(self):
        dao = SalesDao()
        return dao.profitreport()
