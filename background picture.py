from PIL import Image
import matplotlib.pyplot as plt
img = Image.open("posters/001.jpeg")
print (f"原图尺寸：{img.size}")
small_img = img.resize((200,300))
print(f"缩放后的尺寸：{small_img.size}")
canvas=Image.new("RGB",(400,400),"white")
canvas.paste(small_img,(100,50))
plt.imshow(canvas)
plt.axis("off")
plt.show()
from pathlib import Path
posters_dir = Path("posters")
images = []
for p in posters_dir.iterdir():
    if p.suffix.lower() in [".jpg", ".jpeg", ".png"]:
        images.append(p)
images = sorted(images, key=lambda p: p.name)
thumb_w,thumb_h = 150,200
cols,rows = 5,5
canvas=Image.new("RGB",(thumb_w*cols,thumb_h*rows),"white")
for i,p in enumerate(images):
    img=Image.open(p).resize((thumb_w,thumb_h))
    row = i//5
    col = i%5
    x = col*thumb_w
    y = row*thumb_h
    canvas.paste(img,(x,y))
plt.imshow(canvas)
plt.axis("off")
plt.show()    