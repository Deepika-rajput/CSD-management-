
import os
class customer:
    def _init_(self):
        self._cust_id=0
        self._cname=""
        self._address=""
        self._phno=""
    def getcustid(self):
        return self.cust_id
    def getcustnm(self):
        return self._cname
    def getcustadd(self):
        return self._address
    def getphnno(self):
        return self.phno
    #---to set the values---
    def setcustid(self,cid):
        self._cust_id=int(cid)
    def setcustnm(self,cnm):
        self._cname=cnm
    def setcustadd(self,add):
        self._address=add
    def setphno(self,ph1):
        self._phno=ph1
    def cust_input(self,custid):
        print("=======================================================================")
        print("CUST NO.")
        self._cust_id=custid
        print(self._cust_id)
        self._cname=input("name of CUST:")
        self._address=input("ADDRESS")
        self._phno=input("PHONE NO.")
        print("========================================================================")
    def show_cust(self):
        print("========================================================================")
        print("CUST NO:",self._cust_id)
        print("NAME OF CUST:",self._cname)
        print("ADDRESS:",self._address)
        print("PHONE NO.",self._phno)
        print("=========================================================================")
    def showallcust(self):
        print(self._cust_id,"\t\t",self._cname,"\t\t",self._address,"\t\t",self._phno)
    def showcustdatamulti(self):
        print("=========================================================================")
        print("CUST NO:",self._cust_id)
        print("NAME OF CUSTID:",self._cname)
        print("ADDRESS:",self._address)
        print("PHONE NO:",self._phno)
        print("=========================================================================")
def giveno():
    count=1000
    import mysql.connector as ms
    mycon=ms.connect(host='localhost',user='root',passwd='*2002*d@',database='csd')
    print(mycon)
    mycur=mycon.cursor()
    query=("SELECT COUNT(*) FROM customer")
    q=("SELECT MAX(custid) FROM customer")
    mycur.execute(query)
    rc=mycur.fetchone()
    tmp=rc[0]
    print(tmp)
    if tmp==0:
        count=1001
    else:
        q=("SELECT MAX(custid)FROM customer")
        mycur.execute(q)
        rc=mycur.fetchone()
        count=rc[0]
        count+=1
    mycur.close()
    mycon.close()
    return count
def writecustdata():
    try:
        cobj=customer()
        import mysql.connector as ms
        mycon=ms.connect(host='localhost',user='root',passwd='*2002*d@',database='csd')
        print(mycon)
        mycur=mycon.cursor()
        Query=("INSERT INTO customer VALUES(%s,%s,%s,%s)")
        cno=giveno()
        cobj.cust_input(cno)
        data=(cobj.getcustid(),cobj.getcustnm(),cobj.getcustadd(),cobj.getphno())
        mycur.execute(Query,data)
        mycon.commit()
        mycur.close()
        mycon.close()
    except mysql.connector.Error as err:
        print(err)
        mycon.close()
def displayallcustdata():
    try:
        cobj=customer()
        import mysql.connector as ms
        mycon=ms.connect(host='localhost',user='root',passwd='*2002*d@',database='csd')
        print(mycon)
        mycur=mycon.cursor()
        Query=("SELECT * FROM customer")
        mycur.execute(Query)
        rc=mycur.fetchall
        print("CUSTID\t\tCUSTNAME\t\tCUSTADDRESS\t\tCUSTPHONE")
        for x in rc:
            cobj.setcustid(x[0])
            cobj.setcustnm(x[1])
            cobj.setcustadd(x[2])
            cobj.setphno(x[3])
            cobj.showallcust()
        input("press the key")
        os.system("cls")
        mycur.close()
        mycon.close()
    except mysql.connector.Error as err:
        print(err)
        mycon.close()
def searchdisplaycustdata():
    try:
        cobj=customer()
        import mysql.connector as ms
        mycon=ms.connect(host='localhost',user='root',passwd='*2002*d@',database='csd')
        print(mycon)
        mycur=mycon.cursor() 
        cno=int(input("enter cust id"))
        Query=("SELECT * FROM customer WHERE custid=%s")
        data=(cno)
        mycur.execute(Query,data)
        rc=mycur.fetchone()
        print("CUSTID\t\tCUSTNAME\t\tCUSTADDRESSS\t\tCUSTPHONE")
        cobj.setcustid(rc[0])
        cobj.setcustnm(rc[1])
        cobj.setcustadd(rc[2])
        cobj.setphno(rc[3])
        cobj.showallcust()
        input("press the key")
        os.system("cls")
        mycur.close()
        mycon.close()
    except mysql.connector.Error as err:
        print(err)
        mycon.close()
def search_mod_custnm():
    try:
        cobj=customer()
        import mysql.connector as ms
        mycon=ms.connect(host='localhost',user='root',passwd='*2002*d@',database='csd')
        print(mycon)
        mycur=mycon.cursor()
        cno=int(input("enter cust id"))
        rc1=searchchcustdata(cno)
        if rc1:
            cnm=input("enter the name")
            Query=("UPDATE customer SET custname=%s WHERE custid=%s")
            data=(cnm,cno)
            mycur.execute(Query,data)
            mycon.commit()
            print(mycur.rowcount,"record(s) affected")
            mycur.close()
            mycon.close()
    except mysql.connector.Error as err:
        print(err)
        mycon.close()
def search_mod_custadd():
    try:
        cobj=customer()
        import mysql.connector as ms
        mycon=ms.connect(host='localhost',user='root',passwd='*2002*d@',database='csd')
        print(mycon)
        mycur=mycon.cursor()
        cno=int(input("enter cust id"))
        rc1=searchcustdata(cno)
        if rc1:
            cad=input("enter the new address")
            Query=("UPDATE customer SET custadd=%s WHERE custid=%s")
            data=(cad,cno)
            mycur.execute(Query,data)
            mycon.commit()
            print(mycur.rowcount,"record(s) affected")
            mycur.close()
            mycon.close()
    except mysql.connector.Error as err:
        print(err)
        mycon.close()
def search_mod_custphno():
    try:
        cobj=customer()
        import mysql.connector as ms
        mycon=ms.connect(host='localhost',user='root',passwd='*2002*d@',database='csd')
        print(mycon)
        mycur=mycon.cursor()
        cno=int(input("enter cust id"))
        rc1=searchcustdata(cno)
        if rc1:
            cph=input("enter the new phone number")
            Query=("UPDATE customer SET custphno=%s WHERE custid=%s")
            data=(cph,cno)
            mycur.execute(Query,data)
            mycon.commit()
            print(mycur.rowcount,"record(s) affected")
            mycon.close()
            mycur.close()
    except mysql.connector.Error as err:
        print(err)
        mycon.close()
def search_del_cust():
    try:
        cobj=customer()
        import mysql.connector as ms
        mycon=ms.connect(host='localhost',user='root',passwd='*2002*d@',database='csd')
        print(mycon)
        mycur=mycon.cursor()
        cno=int(input("enter cust id"))
        rc1=searchcustdata(cno)
        if rc1:
            Query=("DELETE FROM customer WHERE custid=%s")
            data=(cno)
            mycur.execute(Query,data)
            mycon.commit()
            print(mycur.rowcount,"record(s) affected")
            mycon.close()
            mycur.close()
    except mysql.connector.Error as err:
        print(err)
        mycon.close()
def searchcustdata(scid):
    try:
        cobj=customer()
        import mysql.connector as ms
        mycon=ms.connect(host='localhost',user='root',passwd='*2002*d@',database='csd')
        print(mycon)
        mycur=mycon.cursor()
        Query=("SELECT * FROM customer WHERE custid=%s")
        data(scid)
        mycur.execute(Query,data)
        rc=mycur.fetchone()
        if rc:
             print("CUSTID\t\tCUSTNAME\t\tCUSTADDRESS\t\tCUSTPHONE")
             cobj.setcustid(rc[0])
             cobj.setcustnm(rc[1])
             cobj.setcustadd(rc[2])
             cobj.setphno(rc[3])
             cobj.showall()
             input("press the key")
             os.system("cls")
             mycon.close()
             mycur.close()
        return rc
    except mysql.connector.Error as err:
        print(err)
        mycon.close()
