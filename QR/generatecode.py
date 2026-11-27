import qrcode
def generate_code(url):
    file_path = "QRCODE.png"

    qr = qrcode.QRCode()
    qr.add_data(url)

    img = qr.make_image()
    img.save(file_path)
    print("Your QR is generated !")