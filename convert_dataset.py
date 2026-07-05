import cv2

mask = cv2.imread(
    "dataset/FoodSeg103/Images/ann_dir/train/00000000.png",
    cv2.IMREAD_UNCHANGED
)

binary = (mask == 48).astype("uint8") * 255

contours, _ = cv2.findContours(
    binary,
    cv2.RETR_EXTERNAL,
    cv2.CHAIN_APPROX_SIMPLE
)

print("Number of contours:", len(contours))

if len(contours) > 0:
    print("Points in first contour:", len(contours[0]))