print("hello python")
print("Fk u world")
count=25
name = "001.jpeg"
price = 99.99
is_ready = True
print("不加f;图片数量{count},第一张{name}")
print(f"加f;图片数量{count},第一张{name}")
files = []
files.append("001.jepg")
files.append("002.jepg")
print(files)
print(len(files))
for f in files:
    print(f)
for f in files:
    if f.endswith(".jpeg"):
        print("JPEG:",f)
names = ["a.jpg","b.png","c.txt","d.jpeg"] 
images = []
for n in names:
    if n.endswith(".jpg") or n.endswith(".png") or n.endswith(".jpeg"):
        images.append(n)
print(images)
print(len(images))          