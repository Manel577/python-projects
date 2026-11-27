from displayrooms import display_rooms,search_available_rooms,search_by_room,make_reservation,calculation_booking_price,cancel_reservation,customer_booking_details_byname,customer_booking_details_byid,expected


print("1. Display rooms")
print("2. Search available rooms")
print("3. search by room")
print("4. make reservation")
print("5. calculation_booking_price")
print("6. cancel reservation")
print("7. search customer booking details byid")
print("8.search customer booking details byname")
print("9.calculate expected ")
print("10. exit")

while True:
    number = int (input("enter a number: "))
    if number == 1:
        display_rooms()
    elif number == 2:
        search_available_rooms()
    elif number == 3:
        search_by_room()
    elif number == 4:
        make_reservation()
    elif number == 5:
        calculation_booking_price()
    elif number == 6:
        cancel_reservation()
    elif number == 7:
        customer_booking_details_byid()
    elif number == 8:
        customer_booking_details_byname()
    elif number == 9:
        expected()
    elif number == 10:
        break
    else:
        print("number out of range!")
