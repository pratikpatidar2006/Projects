from dao.shopdao import Shopdao
from dao.shopdao import PurchaseDao

class ShopService:
     
     def additem(self,shop):
           dao=Shopdao()
           dao.saveitem(shop)
           print("Service Processing Items...")
           

     def displayitems(self):
        dao = Shopdao()
        shops = dao.displayitems()
        return shops                      
    
     def displaybyid(self,pid):
         dao=Shopdao()
         shops=dao.displaybyid(pid)
         return shops   
  
     def getbyName(self,name):
         dao=Shopdao()
         shops=dao.displaybyName(name)
         return shops 
    
     def updateitem(self,pid,name,brand,costprice,sellprice,location,exp_date):
          dao=Shopdao()
          shop=dao.updateitem(pid,name,brand,costprice,sellprice,location,exp_date)
          return shop
      
     def deleteitem(self,pid):
           dao=Shopdao()
           shop=dao.deleteitem(pid)     
           return shop  
       
     def addstock(self,pid,quantity):
           dao=Shopdao()
           shop=dao.addstock(pid,quantity)
           return shop 
     
     def lowstock(self,quantity):
            dao=Shopdao()
            shop=dao.lowstock(quantity)
            return shop
      
     def checkexpiry(self,exp_date):
            dao=Shopdao() 
            shop=dao.checkexpiry(exp_date)
            return shop
     
     def addsupplier(self,supplier):
           dao=Shopdao()
           dao.addsupplier(supplier)
           
     def modifysupplier(self,sid,name,contact,email,company,address):
           dao=Shopdao()
           shop=dao.updatesupplier(sid,name,contact,email,company,address)       
           return shop
     
     def deletesupplier(self,sid):
           dao=Shopdao()
           shop=dao.deletesupplier(sid)
           return shop
    
     def searchsupplier(self,sid):
           dao=Shopdao()
           suppliers=dao.searchsupplier(sid)
           return suppliers
    
     def displaysupplier(self):
            dao=Shopdao()
            suppliers=dao.displaysupplier()
            return suppliers 
      




class PurchaseService:

    def addpurchase(self, sid, purchase_date, items):

        dao = PurchaseDao()

        purchase_id = dao.addpurchase(
            sid, purchase_date, items
        )

        print("Purchase Added Successfully!")
        return purchase_id

    def displaypurchases(self):

        dao = PurchaseDao()
        return dao.displaypurchases()

    def purchasedetails(self, purchase_id):

        dao = PurchaseDao()
        return dao.purchasedetails(purchase_id)

    def searchpurchase(self, purchase_id):

        dao = PurchaseDao()
        return dao.searchpurchase(purchase_id)
      