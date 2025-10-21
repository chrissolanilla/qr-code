import qrcode
from PIL import Image

qr = qrcode.QRCode(
    version=1,
    error_correction=qrcode.constants.ERROR_CORRECT_H,
    box_size=10,
    border=4,
)
qr.add_data("https://chrissolanilla.com")
qr.make(fit=True)

img = qr.make_image(fill_color="black", back_color="white").convert("RGB")

logo = Image.open("lowres.png").convert("RGBA")

argument = float(input("Enter a value between 0 and 1(0.2-0.3 reccomended since bigger pictures can make it not work): "))


qr_width, qr_height = img.size
logo_size = int(qr_width * argument)
logo = logo.resize((logo_size, logo_size))

logo_pos = ((qr_width - logo_size) // 2, (qr_height - logo_size) // 2)
img.paste(logo, logo_pos, mask=logo)

img.save("qr_code_with_logo.png")
print("QR saved as qr_code_with_logo.png")

