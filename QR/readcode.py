import cv2
from pyzbar.pyzbar import decode
def readcode():
    Qrcodepng = input("enter the name of your QRcode: ")
    if Qrcodepng[-1:-5:-1] != "gnp.":
        Qrcode = Qrcodepng + ".png"
    else :
        Qrcode = Qrcodepng 
    img = cv2.imread(Qrcode)

    for i in decode(img):
        print(i.type)
        print(i.data.decode('utf-8'))