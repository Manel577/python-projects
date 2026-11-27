def add_new_book(books):
    the_name = input("Enter The name of the new book!: ")
    the_author = input("Enter The name of the author!: ")
    books.append({"name":the_name,"author":the_author,"state":"Available","how_many":0})

def display_available_books(books):
    print("Book title         /      Author      /     State")
    for i in books:
        print(i["name"],"   /   ",i["author"],"   /    ",i["state"])

def search_book(books):
    available = False
    search_name_book= input("Enter The name of the book or the author!: ")
    for i in books:
        if i["name"].lower() == search_name_book.lower() or i["author"].lower() == search_name_book.lower():
            print("The Book is Available in our Library !!!")
            available = True
    if available == False:
        print("The Book is NOT Available in our Library !!!")



     

        

