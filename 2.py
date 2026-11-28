
from pathlib import Path
poster_dir = Path("posters")
files = list(poster_dir.iterdir())
print(f"文件总数：{len(files)}")
files = sorted(files,key=lambda p : p.name)
print(f"第一个文件：{files[0].name}")
print(f"最后一个文件：{files[-1].name}")
from PIL import Image
img =Image.open("posters/001.jpeg")
print(img.size)
print(img.mode)
import matplotlib.pyplot as plt
plt.imshow(img)
plt.axis("off")
plt.show()