from database.connection import Database
from model.shop import Shop
from model.supplier import Supplier



class Shopdao:
       
       def saveitem(self,shop):
            print(" DAO..... saving item ")
            db=Database()
            connection=db.connect()
            cursor=connection.cursor()
            query = """
INSERT INTO itemlist
(pid, name, brand, costprice, sellprice,
 quantity, location, exp_date)
VALUES (%s,%s,%s,%s,%s,%s,%s,%s)
"""         
            values = (shop.pid,shop.name,shop.brand,shop.costprice,shop.sellprice,shop.quantity,shop.location,shop.exp_date)
            cursor.execute(query, values)
            connection.commit()
            print("Add Item Succesfully.....")
            cursor.close()
            connection.close()

            
            
       def displayitems(self):
            db=Database()
            connection=db.connect() 
            cursor=connection.cursor()
            query="select * from ITEMLIST"
            cursor.execute(query) 
            rows=cursor.fetchall()
            shops=[]
            for row in rows:
                shops.append(Shop(row[0],row[1],row[2],row[3],row[4],row[5],row[6]))
            
            cursor.close()
            connection.close()
            return shops    
    
       def displaybyid(self,pid):
            db=Database()
            connection=db.connect()
            cursor=connection.cursor()
            query="select * from Itemlist where pid=%s"            
            cursor.execute(query,(pid,))
            row=cursor.fetchone()
            cursor.close()
            connection.close()
            if row is not None:
                 shop=Shop(row[0],row[1],row[2],row[3],row[4],row[5],row[6])
                 return shop
            return None 
      
       def displaybyName(self,name):
             db=Database()
             connection=db.connect()
             cursor=connection.cursor()
             query="select * from Itemlist where name=%s"
             cursor.execute(query,(name,))
             rows=cursor.fetchall()
             shops=[]
             for row in rows:
                shops.append(Shop(row[0],row[1],row[2],row[3],row[4],row[5],row[6]))
            
             cursor.close()
             connection.close()
             return shops  

       def displaybyname(self,name):
             return self.displaybyName(name) 
       
       def updateitem(self,pid,name,brand,costprice,sellprice,location,exp_date):
              dao=Database()
              connection=dao.connect()
              cursor=connection.cursor()
              query="update ITEMLIST set name=%s , costprice=%s,sellprice=%s,brand=%s,location=%s,exp_date=%s where pid=%s"
              values=(name,costprice,sellprice,brand,location,exp_date,pid)
              cursor.execute(query,values)
              update=cursor.rowcount
              connection.commit()
              cursor.close()
              connection.close()
              return update>0
        
       def deleteitem(self,pid):
            db=Database()
            connection=db.connect()    
            cursor=connection.cursor()      
            query="delete  from ITEMLIST where pid=%s" 
            cursor.execute(query,(pid,))
            connection.commit()
            result=cursor.rowcount
            cursor.close()
            connection.close()
            return result 
       
       def addstock(self,pid,quantity):
            db=Database()
            connection=db.connect()    
            cursor=connection.cursor()  
                
            query="update ITEMLIST set quantity=quantity+%s where pid=%s" 
            cursor.execute(query,(quantity,pid))
            connection.commit()
            result=cursor.rowcount
            cursor.close()
            connection.close()
            return result 
       
       def lowstock(self,quantity):
     
             db=Database()
             connection=db.connect()
             cursor=connection.cursor()
             query="select * from Itemlist where quantity<%s"
             cursor.execute(query,(quantity,))
             rows=cursor.fetchall()
             shops=[]
             for row in rows:
                shops.append(Shop(row[0],row[1],row[2],row[3],row[4],row[5],row[6]))
            
             cursor.close()
             connection.close()
             return shops  
        
       def checkexpiry(self,exp_date):
              db=Database()
              connection=db.connect()
              cursor=connection.cursor()
              query="select * from Itemlist where exp_date<%s"
              cursor.execute(query,(exp_date,))
              rows=cursor.fetchall()
              shops=[]
              for row in rows:
                 shops.append(Shop(row[0],row[1],row[2],row[3],row[4],row[5],row[6]))
             
              cursor.close()
              connection.close()
              return shops   
         
       def addsupplier(self,supplier):
            db=Database()
            connection=db.connect()
            cursor=connection.cursor()
            query = """INSERT INTO supplier(name, contact, email, company, address)VALUES (%s,%s,%s,%s,%s)"""
            values = (supplier.name,supplier.contact,supplier.email,supplier.company,supplier.address)
            cursor.execute(query,values)
            print("Add Supplier Succesfully.....")
            connection.commit()
            cursor.close()
            connection.close()
        
       def updatesupplier(self,sid,name,contact,email,company,address):
             db=Database()
             connection=db.connect()
             cursor=connection.cursor()
             query="update supplier set name=%s,contact=%s,email=%s,company=%s,address=%s where sid=%s"
             values=(name,contact,email,company,address,sid)
             cursor.execute(query,values)
             connection.commit()
             result = cursor.rowcount
             print("...........Supplier Updated Done..........")
             cursor.close()
             connection.close()        
             return result
        
       def deletesupplier(self,sid):
             db=Database()
             connection=db.connect()
             cursor=connection.cursor()
             query="delete from supplier where sid=%s"
             cursor.execute(query,(sid,))
             connection.commit()
             result=cursor.rowcount
             cursor.close()
             print("Supplier Deleted Succesfully....")
             connection.close()
             return result
        
       def searchsupplier(self,sid):
             db=Database()
             connection=db.connect()
             cursor=connection.cursor()
             query="select * from supplier where sid=%s"
             cursor.execute(query,(sid,))
             suppliers=[]
             rows=cursor.fetchall()
             for row in rows:
                 suppliers.append(Supplier(row[0],row[1],row[2],row[3],row[4],row[5]))
             cursor.close()
             connection.close()    
             return suppliers
        
       def displaysupplier(self):
             db=Database()
             connection=db.connect()
             cursor=connection.cursor()
             query="select * from supplier"
             cursor.execute(query) 
             rows=cursor.fetchall()
             suppliers=[]
             for row in rows:
                 suppliers.append(Supplier(row[0],row[1],row[2],row[3],row[4],row[5]))
             cursor.close()
             connection.close()    
             return suppliers

class PurchaseDao:

    def addpurchase(self, sid, purchase_date, items):

        db = Database()
        connection = db.connect()
        cursor = connection.cursor()

        try:
            total_amount = 0

            # Calculate total amount
            for item in items:
                total_amount += item.subtotal

            # Insert purchase master record
            query = """
            INSERT INTO purchase
            (sid, purchase_date, total_amount)
            VALUES (%s, %s, %s)
            """

            cursor.execute(query, (sid, purchase_date, total_amount))

            purchase_id = cursor.lastrowid

            # Insert purchase details and update stock
            for item in items:

                query = """
                SELECT pid FROM itemlist WHERE pid=%s
                """

                cursor.execute(query, (item.pid,))

                if cursor.fetchone() is None:
                    raise Exception(f"Product ID {item.pid} not found")

                if item.quantity <= 0 or item.purchase_price < 0:
                    raise Exception("Invalid quantity or purchase price")

                subtotal = item.quantity * item.purchase_price

                query = """
                INSERT INTO purchase_details
                (purchase_id, pid, quantity, purchase_price, subtotal)
                VALUES (%s, %s, %s, %s, %s)
                """

                values = (
                    purchase_id,
                    item.pid,
                    item.quantity,
                    item.purchase_price,
                    subtotal
                )

                cursor.execute(query, values)

                # Update item stock
                query = """
                UPDATE itemlist
                SET quantity = quantity + %s,
                    costprice = %s
                WHERE pid = %s
                """

                cursor.execute(
                    query,
                    (item.quantity, item.purchase_price, item.pid)
                )

            connection.commit()

            return purchase_id

        except Exception:
            connection.rollback()
            raise

        finally:
            cursor.close()
            connection.close()

    def displaypurchases(self):

        db = Database()
        connection = db.connect()
        cursor = connection.cursor()

        query = """
        SELECT p.purchase_id, s.name,
               p.purchase_date, p.total_amount
        FROM purchase p
        JOIN supplier s ON p.sid = s.sid
        ORDER BY p.purchase_id DESC
        """

        cursor.execute(query)
        rows = cursor.fetchall()

        cursor.close()
        connection.close()

        return rows

    def purchasedetails(self, purchase_id):

        db = Database()
        connection = db.connect()
        cursor = connection.cursor()

        query = """
        SELECT pd.detail_id, pd.pid, i.name,
               pd.quantity, pd.purchase_price, pd.subtotal
        FROM purchase_details pd
        JOIN itemlist i ON pd.pid = i.pid
        WHERE pd.purchase_id = %s
        """

        cursor.execute(query, (purchase_id,))
        rows = cursor.fetchall()

        cursor.close()
        connection.close()

        return rows

    def searchpurchase(self, purchase_id):

        db = Database()
        connection = db.connect()
        cursor = connection.cursor()

        query = """
        SELECT p.purchase_id, s.name,
               p.purchase_date, p.total_amount
        FROM purchase p
        JOIN supplier s ON p.sid = s.sid
        WHERE p.purchase_id = %s
        """

        cursor.execute(query, (purchase_id,))
        rows = cursor.fetchall()

        cursor.close()
        connection.close()

        return rows
        