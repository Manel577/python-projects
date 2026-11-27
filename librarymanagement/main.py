from books import add_new_book,display_available_books,search_book
from borrow import borrow_book,return_borrow_book,ranking_books
from stochage import save_students_json

books = [
    {"name":"Harry Potter","author":"J.K. Rowling","state":"Available","how_many":0},
    {"name":"The Hobbit","author":"J.R.R. Tolkien","state":"Available","how_many":0},
    {"name":"Pride and Prejudice","author":"Jane Austen","state":"Available","how_many":0},
    {"name":"1984","author":"George Orwell","state":"Available","how_many":0},
    {"name":"The Little Prince","author":"Antoine de Saint-Exupéry","state":"Available","how_many":0},
    {"name":"Les Misérables","author":"Victor Hugo","state":"Available","how_many":0},
    {"name":"The Alchemist","author":"Paulo Coelho","state":"Available","how_many":0},
    {"name":"The Great Gatsby","author":"F. Scott Fitzgerald","state":"Available","how_many":0},
    {"name":"Twenty Thousand Leagues Under the Sea","author":"Jules Verne","state":"Available","how_many":0},
    {"name":"Le tour du monde en quatre-vingts jours","author":"Jules Verne","state":"Available","how_many":0},
    {"name":"The Cockney Angle","author":"Dilly Court","state":"Available","how_many":0}

]
print("1.add new book")
print("2.display available books ")
print("3.search book")
print("4.borrow book ")
print("5.return borrow book ")
print("6.ranking_books ")
print("7.EXIT ")

while True:
    number = int(input("Enter a number: "))
    if number == 1:
        add_new_book(books)
        save_students_json(books)
    elif number == 2:
        display_available_books(books)
    elif number == 3:
        search_book(books)
    elif number == 4:
       date,last_date,name_book,author_name= borrow_book(books)
      
    elif number == 5:
        return_borrow_book(books,date,last_date)
        save_students_json(books)
     
    elif number == 6:
        ranking_books(books)
    elif number == 7:
        break
    else:
       raise ValueError("You are out of range!!!")

