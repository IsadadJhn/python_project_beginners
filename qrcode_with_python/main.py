import qrcode

url = input("Enter the URL:").strip()
file_path = "D:\\CV_Project\\qrcode_with_python\\qrcode\\git_qr.png"

qr = qrcode.QRCode()
qr.add_data(url)

img = qr.make_image()
img.save(file_path)

print("Qr code was generated!")