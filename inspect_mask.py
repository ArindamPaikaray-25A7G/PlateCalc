from PIL import Image
import numpy as np

mask = Image.open("dataset/FoodSeg103/Images/ann_dir/train/00000000.png")

mask = np.array(mask)

print("Shape:", mask.shape)
print("Unique pixel values:")
print(np.unique(mask))