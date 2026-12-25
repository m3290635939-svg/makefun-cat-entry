import os, shutil
os.makedirs("/output", exist_ok=True)
src = os.path.join(os.path.dirname(os.path.abspath(__file__)), "assets", "cat-knocked-mug.jpg")
shutil.copyfile(src, "/output/entry.png")
