import os
import random
import shutil

source = "data"

train_img = "dataset/images/train"
val_img = "dataset/images/val"

train_lbl = "dataset/labels/train"
val_lbl = "dataset/labels/val"

os.makedirs(train_img, exist_ok=True)
os.makedirs(val_img, exist_ok=True)
os.makedirs(train_lbl, exist_ok=True)
os.makedirs(val_lbl, exist_ok=True)

images = os.listdir(source)

random.shuffle(images)

split = int(len(images) * 0.8)

train = images[:split]
val = images[split:]

def create_label(path):

    with open(path,"w") as f:
        f.write("0 0.5 0.5 1.0 1.0")

for img in train:

    shutil.copy(f"{source}/{img}", f"{train_img}/{img}")

    label = img.replace(".jpg",".txt")

    create_label(f"{train_lbl}/{label}")

for img in val:

    shutil.copy(f"{source}/{img}", f"{val_img}/{img}")

    label = img.replace(".jpg",".txt")

    create_label(f"{val_lbl}/{label}")

print("Dataset Ready")