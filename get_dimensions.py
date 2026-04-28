from PIL import Image
import os

files = [
    "/home/ubuntu/upload/__.webp",
    "/home/ubuntu/upload/__-2.webp", 
    "/home/ubuntu/upload/__-1.webp",
    "/home/ubuntu/upload/__-3.png"
]

for f in files:
    img = Image.open(f)
    print(f"{os.path.basename(f)}: {img.size[0]}x{img.size[1]}")
