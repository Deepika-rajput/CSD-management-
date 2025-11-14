import os
import datetime
import product as pr
def cust_purchase():
    try:
        pobj=pr.product()
        mycon
        mycur
        cno=int(input("ENTER CUST ID"))
        Query=("SELECT * FROM customer where custid=%s")
        data=(cno)
        mycur.execute(Query,data)
        rc=mycur.fetchone()
        if rc:
            tmpcustid=rc[0]
            tmpcustnm=rc[1]
            print("CUSTID\tCUSTNAME\tCUSTADDRESS\tCUSTPHONE")
            print(rc[0],"\t",rc[1],"\t",rc[2],"\t",rc[3])
            mycur.close()
            cinv=int(input("ENTER CUST ID"))
            cdt=input("Enter the invoice date(yyyy-mm-dd)")
            while True:
                pr.displaalproddata()
                #prno=int(input("ENTER THE PRODUCT ID"))
                #mycon
                import mysql.connector as ms
                mycon=ms.connect(host='localhost',user='root',passwd='*2002*d@',database='csd')
                print(mycon)
                mycur=mycon.cursor()
                no=int(input("ENTER PRODUCT ID"))
                Query=("SELECT * FROM product WHERE prodid=%s")
                data=(no)
                mycur.execute(Query,data)
                rc=mycur.fetchone()
                print("\tPRODID\PRODNAME\tCOMPANY\tPRODPRICE\tPRODQTY\tDISCOUNT\tDATEOFPURCHASE")
                pobj.setprodid(rc[0])
                pobj.setprodnm(rc[1])
                pobj.setprodcmpy(rc[2])
                pobj.setprodpr(rc[3])
                pobj.setprodqty(rc[4])
                pobj.setproddis(rc[5])
                pobj.setproddate(rc[6])
                pobj.showallprod()
                qt=int(input("Enter the quantity"))
                addcustinvoice(int(rc[0]),(rc[1]),qt,int(rc[3]),cinv,cdt,tmpcustid,tmpcustnm)
                wantmore=input("press(y-yes to continue) or (n-no to exit)")
                if wantmore=="n" or wantmore=="N":
                    break
                os.system("cls")
            mycur.close()
            mycon.close()
    except mysql.Error as err:
        print(err)
        mycon.close()
def modify_purchase():
    tmp=0
    t=0
    try:
        pobj=pr.product()
        import mysql.connector as ms
        mycon=ms.connect(host='localhost',user='root',passwd='*2002*d@',database='csd')
        print(mycon)
        mycur=mycon.cursor()
        ino=int(input("ENTER INVOICE NO"))
        Query=("SELECT prodid,prod_nm,prod_qty,prod_pr,prod_totprice FROM customer_invoice WHERE cust_invoice=%s")
        data=(ino)
        mycur.execute(Query,data)
        rc=mycur.fetchall()
        if rc:
            print("PRODID\t\tPROD NAME\t\tQUANTITY\t\tPRICE\t\tTOTAL PRICE")
            for x in rc:
                print(x[0],"\t\t",x[1],"\t\t",x[2],"\t\t",x[3],"\t\t",x[4])
                ch=input("DO you want to modify quantity(Y/N)")
                if ch=="y" or ch=="Y":
                    nqty=int(input("Enter new Quantity:"))
                    if nqty>int(x[2]):
                        tmp=nqty-int(x[2])
                        q=("UPDATE product SET prod_qty=prod_qty-%s WHERE prodid=%s")
                        d=(tmp,x[0])
                        mycur.execute(q,d)
                        t=nqty*int(x[3])
                        q=("UPDATE customer_invoice SET prod_qty=prod_qty+%s,prod_totprice=%s WHERE prodid=%s AND cust_invoice=%s")
                        d=(tmp,t,x[0],ino)
                        mycur.execute(q,d)
                        mycon.commit()
                        print(mycur.rowcount,"record(s) affected")
                    else:
                        tmp=int(x[2])-nqty
                        q=("UPDATE product SET prod_qty=prod_qty+%s WHERE prodid=%s")
                        d=(tmp,x[0])
                        mycur.execute(q,d)
                        mycon.commit()
                        print(mycur.rowcount,"record(s) affected")
                else:
                    input("----invoice number not found!!!")
                    os.system("cls")
                    mycur.close()
                    mycon.close()
    except mysql.Error as err:
        print(err)
        mycon.close()
def delete_purchase():
    tmp=0
    t=0
    try:
        pobj=product()
        import mysql.connector as ms
        mycon=ms.connect(host='localhost',user='root',passwd='*2002*d@',database='csd')
        print(mycon)
        mycur=mycon.cursor()
        ino=int(input("ENTER INVOICE NO"))
        Query=("SELECT prodid,prod_nm,prod_qty,prod_pr,prod_totprice FROM customer_invoice where cust_invoice=%s")
        data=(ino)
        mycur.execute(Query,data)
        rc=mycur.fetchall()
        if rc:
            print("PRODID\t\tPROD NAME\t\tQUANTITY\t\tPRICE\t\tTOTAL PRICE")
            for x in rc:
                print(x[0],"\t\t",x[1],"\t\t",x[2],"\t\t",x[3],"\t\t",x[4])
                ch=input("DO you want to modify quantity(Y/N)")
                if ch=="y" or ch=="Y":
                    nqty=int(input("Enter new Quantity:"))
                    if nqty>int(x[2]):
                        tmp=int(x[2])
                        q=("UPDATE product SET prod_qty=prod_qty+%s WHERE prodid=%s")
                        d=(tmp,x[0])
                        mycur.execute(q,d)
                        t=nqty*int(x[3])
                        q=("DELETE FROM customer_invoice WHERE prodid=%s AND cust_invoice=%s")
                        d=(x[0],ino)
                        mycur.execute(q,d)
                        mycon.commit()
                        print(mycur.rowcount,"record(s) affected")
                else:
                    input("----invoice no not found")
                    os.system("cls")
                    mycur.close()
                    mycon.close()
    except mysql.Error as err:
        print(err)
        mycon.close()
def addcustinvoice(pid,pname,pqty,pprice,invoice,invoicedt,cid,cname):
    try:
        import mysql.connector as ms
        mycon=ms.connect(host='localhost',user='root',passwd='*2002*d@',database='csd')
        print(mycon)
        mycur=mycon.cursor()
        n=givecustINVOICEno()
        Query=("INSERT INTO customer_invoice VALUES(%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s")
        data=(n,pid,pname,pqty,pprice,pqty*pprice,invoice,"PAID CHEQUEOR OR CASH",cid,cnm,invoicedt)
        mycur.execute(Query,data)
        mycur.close()
        mycur
        Query=("UPDATE product SET prod_qty=prod_qty-%s WHERE prodid=%s")
        data=(pqty,pid)
        mycur.execute(Query,data)
        mycon.commit()
        print(mycur.rowcount,"record(s) affected")
        mycur.close()
        mycon.close()
    except mysql.Error as err:
        print(err)
        mycon.close()
def givecustINVOICEno():
    count=1
    import mysql.connector as ms
    mycon=ms.connect(host='localhost',user='root',passwd='*2002*d@',database='csd')
    print(mycon)
    mycur=mycon.cursor()
    query=("SELECT COUNT(*) FROM customer_invoice")
    q=("SELECT MAX(custinv_id) FROM customer_invoice")
    mycur.execute(query)
    rc=mycur.fetchone()
    tmp=rc[0]
    print(tmp)
    if tmp==0:
        count=1
    else:
        q=("SELECT MAX(custinv_id) FROM customer_invoice")
        mycur.execute(q)
        rc=mycur.fetchone()
        count=rc[0]
        count=count+1
    mycur.close()
    mycon.close()
    return count
def report_all_custinv():
    try:
        import mysql.connector as ms
        mycon=ms.connect(host='localhost',user='root',passwd='*2002*d@',database='csd')
        print(mycon)
        mycur=mycon.cursor()
        Query=("SELECT * FROM customer_invoice")
        mycur.execute(Query)
        rc=mycur.fetchall()
        print("INVOICENO\tPRODNAME\tQTY\tPRODPRICE\tCUST_NAME\t\tINV_DATE\t\tSTATUS")
        #--prodid,prod_nm,prod_qty,prod_pr,prod_totprice,cust_invoice,custinv_status,custid,cust_nm,invoice_date
        for x in rc:
            print(x)
            print(x[6],"\t",x[2],"\t",x[3],"\t",x[5],"\t",x[9],"\t",x[10],"\t",x[7])
        input("press the key")
        os.system("cls")
        mycur.close()
        mycon.close()
    except mysql.Error as err:
        print(err)
        mycon.close()
def report_all_custinv_date():
    try:
        import mysql.connector as ms
        mycon=ms.connect(host='localhost',user='root',passwd='*2002*d@',database='csd')
        print(mycon)
        mycur=mycon.cursor()
        dt=input("Enter the date of invoice(yyyy-mm-dd)")
        Query=("SELECT * FROM customer_invoice WHERE invoice_date=%s")
        data=(dt)
        mycur.execute(Query,data)
        rc=mycur.fetchall()
        print("INVOICENO\tPRODNAME\tQTY\tPRODPRICE\tCUST_NAME\tINV_DATE\tSTATUS")
        for x in rc:
            print(x)
            print(x[6],"\t",x[2],"\t",x[3],"\t",x[5],"\t",x[9],"\t",x[0],"\t",x[7])
        input("press the key")
        os.system("cls")
        mycur.close()
        mycon.close()
    except mysql.Error as err:
        print(err)
        mycon.close()
def report_all_prodinv():
    try:
        import mysql.connector as ms
        mycon=ms.connect(host='localhost',user='root',passwd='*2002*d@',database='csd')
        print(mycon)
        mycur=mycon.cursor()
        Query=("SELECT * FROM product_invoice")
        mycur.execute(Query)
        rc=mycur.fetchall()
        print("INVOICENO\tPRODNAME\tQTY\tPURCHASE DATE\tSTATUS")
        for x in rc:
            print(x)
            print(x[6],"\t",x[2],"\t",x[4],"\t",x[3],"\t",x[5])
        input("press the key")
        os.system("cls")
        mycur.close()
        mycon.close()
    except mysql.Error as err:
        print(err)
        mycon.close()
def report_all_prodinv_date():
    try:
        import mysql.connector as ms
        mycon=ms.connect(host='localhost',user='root',passwd='*2002*d@',database='csd')
        print(mycon)
        mycur=mycon.cursor()
        dt=input("Enter the dateof invoice(yyyy-mm-dd)")
        Query=("SELECT * FROM product_invoice WHERE prodinv_date=%s")
        data=(dt)
        mycur.execute(Query,data)
        rc=mycur.fetchall()
        print("INVOICENO\tPRODNAME\tQTY\tPURCHASE DATE\tSTATUS")
        for x in rc:
            print(x)
            print(x[6],"\t",x[2],"\t",x[4],"\t",x[3],"\t",x[5])
        input("press the key")
        os.system("cls")
        mycuros.close()
        mycon.close()
    except mysql.Error as err:
        print(err)
        mycon.close()
