from pathlib import Path
from PIL import Image
import matplotlib.pyplot as plt
posters_dir = Path("posters")
files=list(posters_dir.iterdir())
images=[]
for p in files:
    if p.suffix.lower() in (".jpg" , ".jpeg" , ".png"):
        images.append(p)
images = sorted(images,key=lambda m:m.name)
print(f"图片总数：{len(images)}")
print(f"第一张：{images[0]}")
print(f"最后一张：{images[-1]}")
img=Image.open(images[0])
plt.imshow(img)
plt.axis("off")
plt.show()
