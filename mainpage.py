import mysql.connector as ms
mycon=ms.connect(host='localhost',user='root',passwd='*2002*d@',database='csd')
print(mycon)
mycur=mycon.cursor()
import canteenmenu as CM
import customers as cust
import product as pr
import invoice_report as inv_rp
def modifyprodshow():
    choice1=""
    choice1=CM.modify_prodmenu()
    while True:
        if choice1==1:
            pr.search_mod_prodnm()
            break
        elif choice1==2:
            pr.search_mod_prodcompy()
            break
        elif choice1==3:
            pr.search_mod_prodprice()
            break
        elif choice1==4:
            pr.search_mod_prodqty()
            break
        elif choice1==5:
            pr.search_mod_proddiscount()
            input("press any key")
            break
        elif choice1==6:
            pr.search_mod_proddate()
            break
        elif choice1==7:
            pr.search_updt_invoice()
            input("--press any key---")
            break
        elif choice1==8:
            main()
        else:
            print("Enter the correct choice")
            input("Enter any key to continue")
            modifyprodshow()
def product_show():
    choice1=""
    choice1=CM.admin_menu()
    while True:
        if choice1==1:
            pr.writeprodata()
            break
        elif choice1==2:
            pr.displaallproddata()
            break
        elif choice1==3:
            pr.searchdisplayprodata()
            break
        elif choice1==4:
            modifyprodshow()
            break
        elif choice1==5:
            pr.search_del_prod()
            input("--press any key--")
            break
        elif choice1==6:
            pr.showallprodinvoice()
            input("--press any key--")
            break
        elif choice1==7:
            main()
        else:
            print("Enter the correct choice")
            input("Enter any key to continue")
            product_show()
def cust_show():
    choice1=""
    choice1=CM.admin_menu1()
    while True:
        if choice1==1:
            cust.writecustdata()
            break
        elif choice1==2:
            cust.displaallcustdata()
            break
        elif choice1==3:
            cust.searchdisplaycustdata()
            break
        elif choice1==4:
            modifyshow()
            break
        elif choice1==5:
            cust.search_del_cust()
            input("---press any key--")
            break
        elif choice1==6:
            main()
        else:
            print("Enter the correct choice")
            input("Press any key to continue")
            cust_show()
def modifyshow():
    choice1=CM.modify_menu()
    while True:
        if choice1==1:
            cust.search_mod_custadd()
            input("--press any key--")
            break
        elif choice1==2:
            cust.search_mod_custadd()
            input("--press any key--")
            break
        elif choice1==3:
            cust.search_mod_custphno()
            input("--press any key--")
            break
        elif choice1==4:
            print("\a")
            break
        else:
            print("Enter the correct choice")
            input("Press any key to continue")
            modifyshow()
def midmenu():
    choice1=CM.middleadminmenu()
    while True:
        if choice1==1:
            cust_show()
            break
        elif choice1==2:
            product_show()
            break
        elif choice1==3:
            canteen_show()
            break
        elif choice1==4:
            print("\a")
            break
        else:
            print("Enter the correct choice")
            input("Press any key to continue")
            choice1=0
            midmenu()
def canteen_show():
    choice1=CM.canteen_menu()
    while True:
        if choice1==1:
            inv_rp.cust_purchase()
            break
        elif choice1==2:
            inv_rp.modify_purchase()
            break
        elif choice1==3:
            inv_rp.delete_purchase()
            break
        elif choice1==4:
            print("\a")
        else:
            print("Enter the correct choice")
            input("Press any key to continue")
            choice1=0
            canteen_show()
def gen_reports():
    choice1=CM.reportmenu()
    while True:
        if choice1==1:
            inv_rp.report_all_custinv()
            break
        elif choice1==2:
            inv_rp.report_all_custinv_date()
            break
        elif choice1==3:
            inv_rp.report_all_prodinv()
            break
        elif choice1==4:
            inv_rp.report_all_prodinv_date()
            break
        elif choice1==5:
            print("\a")
            break
        else:
            print("Enter the correct choice")
            input("Press any key to continue")
            choice1=0
            gen_reports()
def main():
    CM.intro()
    choice=0
    while True:
        choice=CM.main()
        if choice==1:
            CM.myclear()
            gen_reports()
        elif choice==2:
            CM.myclear()
            midmenu()
        elif choice==3:
            exit(1)
        else:
            print("Enter the correct choice")
            input("Enter any key to continue")
c=main()
print(c)
