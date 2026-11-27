from datetime import datetime, timedelta
import json

def borrow_book(books):
    info_borrow=[]
    date = None
    last_date = None
    author_name = None
    available = False
    name_book = input("Enter the name of the book that you want to borrow it: ")
    for i in books:
        if i["name"].lower()==name_book.lower():
            available= True
            if i["state"]=="Available":
                author_name = i["author"]
                i["state"]="Not Available"
                i["how_many"] += 1
                now = datetime.now()
                lastdate = now + timedelta(days=10)
                date = now.strftime("%d%m%Y%H")
                last_date = lastdate.strftime("%d%m%Y%H")

            else:
                print("The book is already borrowed !!")
    if available == False:
        print("The book is not available!!!")
    return date,last_date,name_book,author_name

def return_borrow_book(books,date,last_date):
    name_book = input("Enter the name of the book that you want to return it!!: ")
    available = False
    now = datetime.now()
    now_string = now.strftime("%d%m%Y%H")
    for i in books:
        if i["name"].lower() == name_book.lower():
            i["state"]=="Available"
            available = True
            if now_string>last_date:
                print("ATTENTION!! YOU DID NOT RETURN THE BOOK IN THE DILLY!!")
    if available == False:
        print("The book is not available!!!")



def ranking_books(books):
    for i in books:
        if i["how_many"]>10:
            print(i["name"],"/",i["author"],"⭐⭐⭐⭐⭐")
        elif i["how_many"]>7:
            print(i["name"],"/",i["author"],"⭐⭐⭐⭐")
        elif i["how_many"]>5:
            print(i["name"],"/",i["author"],"⭐⭐⭐")
        elif i["how_many"]>3:
            print(i["name"],"/",i["author"],"⭐⭐")
        elif i["how_many"]>=1:
            print(i["name"],"/",i["author"],"⭐")
        else:
            print(i["name"],"/",i["author"])






            

        





        
