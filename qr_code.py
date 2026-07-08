import qrcode as qr
img = qr.make("https://www.youtube.com/@Hafizi1492")
img.save("channel.png")