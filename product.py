import mysql.connector as ms
mycon=ms.connect(host='localhost',user='root',passwd='*2002*d@',database='csd')
print(mycon)
mycur=mycon.cursor()
import os
import datetime
class product:
    def _init_(self):
        self._prod_id=0
        self._prodname=""
        self.prod_comp=""
        self.prod_price=0
        self.prod_qty=0
        self.prod_dis=0
        self.prod_DOP=0 #date of purchase
    def setprodid(self,pid):
        self._prod_id=int(pid)
    def setprodnm(self,pnm):
        self._prodname=pnm
    def setprodcmpy(self,cpy):
        self._prod_comp=cpy
    def setprodpr(self,pr):
        self._prod_price=int(pr)
    def setprodqty(self,qty):
        self._prod_qty=int(qty)
    def setproddis(self,ds):
        self._prod_dis=int(ds)
    def setproddate(self,dt):
        self._prod_DOP=dt
    def getprodid(self):
        return self._prod_id
    def getprodnm(self):
        return self._prodname
    def getprodcompy(self):
        return self._prod_comp
    def getprodpr(self):
        return self._prod_price
    def getprodqty(self):
        return self._prod_qty
    def getproddis(self):
        return self._prod_dis
    def getproddate(self):
        return self._prod_DOP

    def prod_input(self,pid):
        print("==================================================================================")
        print("PROD NO:")
        self._prod_id=pid
        print(self._prod_id)
        self._prodname=input("NAME OF PRODUCT:")
        self._prod_comp=input("NAME OF PRODUCT COMPANY:")
        self._prod_price=int(input("PRODUCT PRICE"))
        self._prod_dis=int(input("PRODUCT DISCOUNT"))
        self._prod_DOP=input("PRODUCT DATE(yyyy-mm-dd) OF PURCHASEd")
        print("===================================================================================")
    def show_product(self):
        print("===================================================================================")
        print("PROD NO:",self._prod_id)
        print("NAME OF PRODUCT:",self._prodname)
        print("PRODUCT COMPANY:",self._prod_comp)
        print("PRODUCT PRICE:",self._prod_price)
        print("PRODUCT QUANTITY:",self._prod_qty)
        print("PRODUCT DISCOUNT:",self._prod_dis)
        print("PRODUCT OF PURCHASED:",self._prod_DOP)
        print("===================================================================================")
    def showallprod(self):
        print(self.prod_id,"\t",self._prodname,"\t",self._prod_comp,"\t",self._prod_price,"\t\t",self._prod_qty,"\t",self._prod_dis,"\t",self._prod_DOP)
    def showproddatamulti(self):
        print("===================================================================================")
        print("PROD NO:",self._prod_id)
        print("NAME OF PRODUCT:",self._prodname)
        print("PRODUCT COMPANY:",self._prod_comp)
        print("PRODUCT PRICE:",self._prod_price)
        print("PRODUCT QUANTITY:",self._prod_qty)
        print("PRODUCT DISCOUNT:",self._prod_dis)
        print("PRODUCT OF PURCHASED:",self._prod_DOP)
        print("===================================================================================")
def getprodname(prid):
    import mysql.connector as ms
    mycon=ms.connect(host='localhost',user='root',passwd='*2002*d@',database='csd')
    print(mycon)
    mycur=mycon.cursor()
    query=("SELECT prod_nm FROM product WHERE prodid=%s")
    data=(prid)
    mycur.execute(query,data)
    rc=mycur.fetchone()
    tmp=rc[0]
    mycur.close()
    mycon.close()
    return tmp
def giveprodno():
    count=1000
    import mysql.connector as ms
    mycon=ms.connect(host='localhost',user='root',passwd='*2002*d@',database='csd')
    print(mycon)
    mycur=mycon.cursor()
    query=("SELECT COUNT(*) FORM product")
    q=("SELECT MAX(prodid) FROM product")
    mycur.execute(query)
    rc=mycur.fetchone()
    tmp=rc[0]
    print(tmp)
    if tmp==0:
        count=5001
    else:
        q=("SELECT MAX(prodid) FROM product")
        mycur.execute(q)
        rc=mycur.fetchone()
        count=rc[0]
        count=count+1
    mycur.close()
    mycon.close()
    return count
def giveprodINVOICEno():
    count=1
    import mysql.connector as ms
    mycon=ms.connect(host='localhost',user='root',passwd='*2002*d@',database='csd')
    print(mycon)
    mycur=mycon.cursor()
    query=("SELECT COUNT(*) FROM product_invoice")
    q=("SELECT MAX(prodinv_id) FROM product_invoice")
    mycur.execute(query)
    rc=mycur.fetchone()
    temp=rc[0]
    if tmp==0:
        count=1
    else:
         q=("SELECT MAX(prodinv_id) FROM product_invoice")
         mycur.execute(q)
         rc=mycur.fetchone()
         count=count+1
    mycur.close()
    mycon.close()
    return count
def writeprod_invodata(prid,pr_nm,pr_dt,pr_qty,pr_st,prinvo):
    try:
        import mysql.connector as ms
        mycon=ms.connect(host='localhost',user='root',passwd='*2002*d@',database='csd')
        print(mycon)
        mycur=mycon.cursor()
        n=giveprodINVOICEno()
        Query=("INSERT INTO product_invoice values(%s,%s,%s,%s,%s,%s,%s)")
        if pr_st=="PAID" or pr_st=="Paid" or pr_st=="paid":
            data=(n,prid,pr_nm,pr_dt,pr_qty,"CASH OR CHEQUE",prinvo)
        else:
            data=(n,prid,pr_nm,pr_qty,"NOT PAID",prinvo)
        mycur.execute(Query,data)
        mycon.commit()
        mycon.close()
        mycur.close()
    except mysql.connector.Error as err:
        print(err)
        conn.close()
def writeproddata():
    try:
        pobj=product()
        import mysql.connector as ms
        mycon=ms.connect(host='localhost',user='root',passwd='*2002*d@',database='csd')
        print(mycon)
        mycur=mycon.cursor()
        Query=("INSERT INTO product VALUES(%s,%s,%s,%s,%s,%s,%s)")
        no=giveprodno()
        pobj.prod_input(no)
        prodinvo=int(input("Enter the Invoice no"))
        prdstat=input("Enter the status PAID or NOT PAID")
        
        now=pobj.getproddate()
        
        data=(pobj.getprodid(),pobj.getprodnm(),pobj.getprodcompy(),pobj.getprodpr(),pobj.getprodqty(),pobj.getproddis(),now)
        mycur.execute(Query,data)
        mycon,commit()
        mycur.close()
        mycon.close()
        writeprod_invodata(pobj.getprodid(),pobj.getprodnm(),now,pobj.getprodqty(),prdstat,prinvo)
    except mysql.connector.Error as err:
        print(err)
        conn.close()
def displaallproddata():
    try:
        pobj=product()
        import mysql.connector as ms
        mycon=ms.connect(host='localhost',user='root',passwd='*2002*d@',database='csd')
        print(mycon)
        mycur=mycon.cursor()
        Query=("SELECT * FROM product")
        mycur.execute(Query)
        rc=mycur.fetchall()
        print("PRODID\tPRODNAME\tCOMPANY\tPRODPRICE\tPRODQTY\tDISCOUNT\tDATEOFPURCHASE")
        for x in rc:
            pobj.setprodid(x[0])
            pobj.setprodnm(x[1])
            pobj.setprodcmpy(x[2])
            pobj.setprodpr(x[3])
            pobj.setprodqty(x[4])
            pobj.setproddis(x[5])
            pobj.setproddate(x[6])
            pobj.showallprod()
            input("press the key")
            mycur()
            mycon()
    except mysql.connector.Error as err:
        print(err)
        conn.close()
def searchdisplayproddata():
    try:
        pobj=product()
        import mysql.connector as ms
        mycon=ms.connect(host='localhost',user='root',passwd='*2002*d@',database='csd')
        print(mycon)
        mycur=mycon.cursor()
        no=int(input("ENTER PRODUCT ID"))
        Query=("SELECT * FROM product WHERE prodid=%s")
        data=(no)
        mycur.execute(Query,data)
        rc=mycur.fetchone()
        print("PRODID\tPRODNAME\tCOMPANY\tPRODPRICE\tPRODQTY\tDISCOUNT\tDATEOFPURCHASE")
        pobj.setprodid(rc[0])
        pobj.setprodnm(rc[1])
        pobj.setprodcmpy(rc[2])
        pobj.setprodpr(rc[3])
        pobj.setprodqty(rc[4])
        pobj.setproddis(rc[5])
        pobj.setproddate(rc[6])
        pobj.showallprod()
        input("press the key")
        mycur()
        mycon()
    except mysql.connector.Error as err:
        print(err)
        conn.close()
def search_mod_prodnm():
    try:
        pobj=product()
        import mysql.connector as ms
        mycon=ms.connect(host='localhost',user='root',passwd='*2002*d@',database='csd')
        print(mycon)
        mycur=mycon.cursor()
        pno=int(input("ENTER PROD ID"))
        pnm=input("Enter the prod name")
        Query=("UPDATE product SET prod_nm=%s WHERE prodid=%s")
        data=(pnm,pno)
        mycur.execute(Query,data)
        mycon.commit()
        print(mycur.rowcount,"record(s) affected")
        mycur.close()
        mycon.close()
    except mysql.connector.Error as err:
        print(err)
        conn.close()
def search_mod_prodcompy():
    try:
        pobj=product()
        import mysql.connector as ms
        mycon=ms.connect(host='localhost',user='root',passwd='*2002*d@',database='csd')
        print(mycon)
        mycur=mycon.cursor()
        pno=int(input("ENTER PROD ID"))
        pcnm=input("Enter the new company name")
        Query=("UPDATE product SET prod_company=%s WHERE prodid=%s")
        data=(pcnm,pno)
        mycur.execute(Query,data)
        mycon.commit()
        print(mycur.rowcount,"record(s) affected")
        mycur.close()
        mycon.close()
    except mysql.connector.Error as err:
        print(err)
        conn.close()
def search_mod_prodprice():
    try:
        cobj=customer()
        import mysql.connector as ms
        mycon=ms.connect(host='localhost',user='root',passwd='*2002*d@',database='csd')
        print(mycon)
        mycur=mycon.cursor()
        cno=int(input("ENTER PROD ID"))
        cph=input("Enter the new price")
        Query=("UPDATE product SET prod_price=%s WHERE prodid=%s")
        data=(cph,cno)
        mycur.execute(Query,data)
        mycon.commit()
        print(mycur.rowcount(),"record(s) affected")
        mycur.close()
        mycon.close()
    except mysql.Error as err:
        print(err)
        mycon.close()
def search_mod_prodqty():
     try:
        cobj=customer()
        import mysql.connector as ms
        mycon=ms.connect(host='localhost',user='root',passwd='*2002*d@',database='csd')
        print(mycon)
        mycur=mycon.cursor()
        pno=int(input("ENTER PROD ID"))
        pqty=input("Enter the new price")
        prdate=input("Enter purchase date(yyyy-mm-dd)")
        prinvo=int(input("Enter the invoice no:"))
        prdstat=input("Enter the status PAID or NOT PAID")
        Query=("UPDATE product SET prod_qty=prod_qty+%s WHERE prodid=%s")
        data=(pqty,pno)
        mycur.execute(Query,data)
        mycon.commit()
        print(mycur.rowcount(),"record(s) affected")
        mycur.close()
        mycon.close()
     except mysql.Error as err:
         print(err)
         mycon.close()
def search_mod_proddiscount():
     try:
        cobj=customer()
        import mysql.connector as ms
        mycon=ms.connect(host='localhost',user='root',passwd='*2002*d@',database='csd')
        print(mycon)
        mycur=mycon.cursor()
        pno=int(input("ENTER PROD ID"))
        pdis=input("Enter the new discount")
        Query=("UPDATE product SET prod_discount=%s WHERE prodid=%s")
        data=(pdis,pno)
        mycur.execute(Query,data)
        mycon.commit()
        print(mycur.rowcount(),"record(s) affected")
        mycur.close()
        mycon.close()
     except mysql.Error as err:
         print(err)
         mycon.close()
def search_mod_proddate():
     try:
        cobj=customer()
        import mysql.connector as ms
        mycon=ms.connect(host='localhost',user='root',passwd='*2002*d@',database='csd')
        print(mycon)
        mycur=mycon.cursor()
        pno=int(input("ENTER PROD ID"))
        pdt=input("Enter the modified date of purchase")
        Query=("UPDATE product SET prod_purchase=%s WHERE prodid=%s")
        data=(pdt,pno)
        mycur.execute(Query,data)
        mycon.commit()
        print(mycur.rowcount(),"record(s) affected")
        mycur.close()
        mycon.close()
     except mysql.Error as err:
         print(err)
         mycon.close()
def search_del_prod():
     try:
        cobj=customer()
        import mysql.connector as ms
        mycon=ms.connect(host='localhost',user='root',passwd='*2002*d@',database='csd')
        print(mycon)
        mycur=mycon.cursor()
        pno=int(input("ENTER PROD ID"))
        Query=("DELETE FROM product WHERE prodid=%s")
        data=(pno)
        mycur.execute(Query,data)
        mycon.commit()
        print(mycur.rowcount(),"record(s) affected")
        mycur.close()
        mycon.close()
     except mysql.Error as err:
         print(err)
         mycon.close()
def search_updt_invoice():
    try:
        cobj=customer()
        import mysql.connector as ms
        mycon=ms.connect(host='localhost',user='root',passwd='*2002*d@',database='csd')
        print(mycon)
        mycur=mycon.cursor()
        pno=int(input("ENTER INVOICE NO"))
        Query=("SELECT * FROM product_invoice WHERE prodinv_invoiceno=%s")
        data=(pno)
        mycur.execute(Query,data)
        row_count=mycur.count
        rc=mycur.fetchone
        print(mycur.rowcount(),"record(s) affected")
        mycur.close()
        mycon.close()
        if rc:
            print("PRODID\tPRODNAME\tDATE\tPRODQTY\tSTATUS\tINVOICENO")
            print(rc[1],"\t",rc[2],"\t",rc[3],"\t",rc[4],"\t",rc[5],"\t",rc[6])
            if rc[5]=="NOT PAID" or rc[5]=="not paid" or rc[5]=="Not Paid":
                chstat=input("want to pay by CASH OR CHEQUE(Y/N)")
            else:
                print("Please Pay and clear the bils")
        else:
            print("not such invoice exist")
        mycur.close()
        mycon.close()
    except mysql.Error as err:
        print(err)
        mycon.close()
def setstatus(pno1,st):
    try:
        import mysql.connector as ms
        mycon=ms.connect(host='localhost',user='root',passwd='*2002*d@',database='csd')
        print(mycon)
        mycur=mycon.cursor()
        Query=("UPDTAE * FROM product_invoice SET product_invoice=%s WHERE prodinv_invoiceno=%s")
        data(st,pno1)
        mycur.execute(Query,data)
        mycon.commit()
        print(mycur.rowcount,"record(s) affected")
        mycur.close()
        mycon.close()
    except mysql.Error as err:
        print(err)
        mycon.close()
def showallprodinvoice():
    try:
        cobj=customer()
        import mysql.connector as ms
        mycon=ms.connect(host='localhost',user='root',passwd='*2002*d@',database='csd')
        print(mycon)
        mycur=mycon.cursor()
        pno=int(input("ENTER PROD NO"))
        Query=("SELECT * FROM product_invoice WHERE prodid=%s")
        data=(pno)
        mycur.execute(Query,data)
        rc=mycur.fetchall()
        if rc:
            print("PRODID\tPRODNAME\t\tDATE\t\tPRODQTY\tSTATUS\t\tINVOICENO")
            for x in rc:
                print(x[1],"\t",x[2],"\t\t",x[3],"\t\t",x[4],"\t",x[5],"\t\t",x[6])
        else:
            print("not such invoice exists")
        mycur.close()
        mycon.close()
    except mysql.Error as err:
        print(err)
        mycon.close()
