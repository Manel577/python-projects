
import json
rooms =[
    {"ID":100,"room_type":"single","price_per_night":5000,"capacity":2,"status":"available" ,"name":"none","prix":0},
    {"ID":101,"room_type":"double","price_per_night":10000,"capacity":5,"status":"available","name":"none","prix":0},
    {"ID":102,"room_type":"single","price_per_night":7000,"capacity":2,"status":"available" ,"name":"none","prix":0},
    {"ID":103,"room_type":"double","price_per_night":8000,"capacity":7,"status":"available" ,"name":"none","prix":0}
]
def display_rooms():
    n=1
    for i in rooms:
        print(f"room {n} : id : {i['ID']} , room type: {i['room_type']} , price per night: {i['price_per_night']} , capacity: {i['capacity']}, status: {i['status']}")
        n+=1

def search_available_rooms():
    print("Availables rooms are: ")
    for i in rooms:

        if i['status']=='available':
             
            print(f"room : id : {i['ID']} , room type: {i['room_type']} , price per night: {i['price_per_night']} , capacity: {i['capacity']}, status: {i['status']}")

def search_by_room():
    type_room = input("enter the type of room: ")
    for i in rooms:
        if i['status']=='available':
            if  i['room_type'].lower()==type_room.lower():
                 print(f"room : id : {i['ID']} , room type: {i['room_type']} , price per night: {i['price_per_night']} , capacity: {i['capacity']}, status: {i['status']}")
            
        else:
            print("not available")
def make_reservation():
    name = input("enter your name: ")
    ID_room= int(input ("enter the id of room: "))
    for i in rooms:
        if i["ID"] == ID_room:
                if i['status']=='available':
                    i['status']='Not available'
                    i['name'] = name
                    with open("text.json","w",encoding="utf-8") as file:
                        json.dump(rooms,file)
                    break
                else:
                    print("not available")
        

def calculation_booking_price():
    name = input("enter your name: ")
    nights= int(input ("enter the number of nights: "))
    
    for i in rooms:
            if i['name'] == name.strip():
                price = nights * i['price_per_night']
                i['prix'] =price
                print(f"the total price is {price}")
                with open("text.json","w",encoding="utf-8") as file:
                    json.dump(rooms,file)
                 
                break
            else: 
                print("name not found")
     


def cancel_reservation():
    theid = int(input("enter the id: "))
    for i in rooms:
        if i['ID']==theid:
            if i['status']=='Not available':
                i['status']='available'
                i['name'] ='none'
                i['prix'] =0
                with open("text.json","w",encoding="utf-8") as file:
                    json.dump(rooms,file)

def customer_booking_details_byname():
    name = input("enter the name: ")
    for i in rooms:
        if i['name'] == name:
            print(f"room  : id : {i['ID']} , room type: {i['room_type']} , price per night: {i['price_per_night']} , capacity: {i['capacity']}, status: {i['status']}")


def customer_booking_details_byid():
    theid = int(input("enter the id: "))
    for i in rooms:
        if i['ID']==theid:
            print(f"room  : id : {i['ID']} , room type: {i['room_type']} , price per night: {i['price_per_night']} , capacity: {i['capacity']}, status: {i['status']}")
            break

def expected():
    total = 0
    for i in rooms:
        total+=i['prix']
    print(f"the total is {total}")




    









                 


                
                
                    



                 
    


    
            