# import qrcode
# nam=qrcode.make("Vishnusai S Shetty")
# nam.save("qr.png")


# print("QR Code saved successfully!")

import qrcode
from PIL import Image

qr = qrcode.QRCode(version=1 , error_correction= qrcode.constants.ERROR_CORRECT_H , box_size=20 , border=5)
qr.add_data("Vishnusai S Shetty")
qr.make(fit=True)
img = qr.make_image(fill_color = "black" , back_color =  "green")
img.save("Advanced qrcode.png")