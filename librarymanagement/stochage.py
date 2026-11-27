import json
def save_students_json(books):
    with open("libraryinfo.json","w",encoding="utf-8") as file:
        json.dump(books,file,indent=4)
         
        