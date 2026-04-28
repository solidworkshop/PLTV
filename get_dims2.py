from PIL import Image
Image.MAX_IMAGE_PIXELS = None

files = [
    "/home/ubuntu/upload/__.webp",
    "/home/ubuntu/upload/__-2.webp", 
    "/home/ubuntu/upload/__-1.webp",
    "/home/ubuntu/upload/__-3.png"
]

for f in files:
    img = Image.open(f)
    print(f"{f}: {img.size[0]}x{img.size[1]}")
