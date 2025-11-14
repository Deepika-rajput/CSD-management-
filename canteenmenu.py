import mysql.connector as ms
mycon=ms.connect(host='localhost',user='root',passwd='*2002*d@',database='csd')
print(mycon)
mycur=mycon.cursor()
import platform
import os
def myclear():
    if platform.system()=="Windows":
        print(os.system("cls"))
def intro():
    mycur
    print("**************************************************************")
    print("****WELCOME-----TO-----CANTEEN-----MANAGEMENT-----SYSTEM******")
    print("**************************************************************")
def main():
    ch=0
    myclear()
    intro()
    print("==========================MAIN MENU===========================")
    print("01-PRODUCTS REPORT GENERATOR")
    print("02-ADMINISTRATOR")
    print("03-EXIT")
    print("==============================================================")
    ch=int(input("select your option from(1-3)"))
    return ch
def middleadminmenu():
    ch=0
    myclear()
    intro()
    print("==================CUSTOMER-PRODUCTS MENU=======================")
    print("01-CUSTOMERS MENU")
    print("02-PRODUCTS MENU")
    print("03-CANTEEN SALE MENU")
    print("04-BACK TO MAIN MENU")
    print("===============================================================")
    ch=int(input("select your option from(1-4)"))
    return ch
def canteen_menu():
    ch=0
    myclear()
    intro()
    print("=====================CANTEEN SALE MENU=========================")
    print("01-ADD CUSTOMER PURCHASE")
    print("02-MODIFY CUSTOMER PURCHASE")
    print("03-DELTE CUSTOMER PURCHASE")
    print("04-BACK TO MAIN MENU")
    print("===============================================================")
    ch=int(input("select your option from(1-4)"))
    return ch
def admin_menu1():
    ch=0
    myclear()
    intro()
    print("========================ADMIN MENU=============================")
    print("01-CREATE CUSTOMER DETAILS")
    print("02-DISPLAY ALL CUSTOMER DETAILS")
    print("03-SEARCH RECORD(QUERY)")
    print("04-MODIFY CUSTOMERS RECORDS")
    print("05-DELETE CUSTOMERS RECORDS")
    print("06-BACK TO MAIN MENU")
    ch=int(input("select your option from(1-6)"))
    return ch
def admin_menu():
    ch=0
    myclear()
    intro()
    print("========================ADMIN MENU==============================")
    print("1-CREATE PRODUCTS")
    print("2-DISPLAY ALL PRODUCTS AVAILABEL")
    print("3-SEARCH RECORD(QUERY)")
    print("4-MODIFY PRODUCTS")
    print("5-DELETE PRODUCTS")
    print("6-DISPLAY ALL INVOICES PAID OR NOT PAID")
    print("7-BACK TO MAIN MENU")
    ch=int(input("select your option from(1-7)"))
    return ch
def modify_menu():
    ch=0
    myclear()
    intro()
    print("=========================MODIFY MENU============================")
    print("1-MODIFY CUSTOMER NAME")
    print("2-MODIFY CUSTOMER ADDRESS")
    print("3-MODIFY CUSTOMER PHONE NO.")
    print("4-BACK TO MAIN MENU")
    ch=int(input("select your option from(1-4)"))
    return ch
def modify_prodmenu():
    ch=0
    myclear()
    intro()
    print("=======================MODIFY PRODUCT MENU======================")
    print("1-MODIFY PRODUCT NAME")
    print("2-MODIFY PRODUCT COMPANY")
    print("3-MODIFY PRODUCT PRICE")
    print("4-MODIFY PRODUCT QUANTITY")
    print("5-MODIFY PRODUCT DISCOUNT")
    print("6-MODIFY PRODUCT PURCHASE DATE")
    print("7-MODIFY PRODUCT INVOICE PAID OR NOT PAID")
    print("8-BACK TO MAIN MENU")
    ch=int(input("select your option from(1-8)"))
    return ch
def reportmenu():
    ch=0
    myclear()
    intro()
    print("===========================REPORTS MENU==========================")
    print("1-DISPLAY ALL CUSTOMERS INVOICE")
    print("2-DISPLAY ALL CUSTOMERS INVOICE BY INVOICE NO.")
    print("3-DISPLAY ALL CUSTOMERS INVOICE DATEWISE")
    print("4-DISPLAY ALL THE PRODUCT INVOICE")
    print("5-DISPLAY PRODUCT INVOICE BY INVOICE NO.")
    print("6-DISPLAY ALL PRODUCT INVOICE DATEWISE")
    print("7-BACK TO MAIN MENU")
    ch=int(input("select your option from(1-7)"))
    return ch
