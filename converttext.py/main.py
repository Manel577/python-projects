from library import text_convert
from convertfile import file_covert
import pyttsx3

print("1.covert a text")
print("2.convert a text file")
print("3.exit")

while True:
    number = int (input("Enter a number"))
    if number == 1 :
        text_convert()
    elif number == 2:
        file_covert()
    elif number == 3:
        break
    else:
        print("the number is out of range")


