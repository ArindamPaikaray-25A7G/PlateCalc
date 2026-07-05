from ultralytics import YOLO

# ------------------------------
# Calorie Database
# ------------------------------
food_calories = {
    "pizza": 266,
    "apple": 52,
    "banana": 89,
    "orange": 47,
    "cake": 350,
    "donut": 452,
    "hot dog": 290,
    "sandwich": 250,
    "broccoli": 34,
    "carrot": 41
}

# ------------------------------
# Load YOLOv8 Segmentation Model
# ------------------------------
model = YOLO("yolov8n-seg.pt")

# ------------------------------
# Image Path
# ------------------------------
image_path = "images/food.jpg.png"

# ------------------------------
# Run Prediction
# ------------------------------
results = model.predict(
    source=image_path,
    save=True,
    conf=0.25
)

print("\nDetected Food Items:\n")

total_calories = 0

for result in results:
    boxes = result.boxes

    if boxes is None:
        continue

    for box in boxes:
        class_id = int(box.cls[0])
        class_name = model.names[class_id]
        confidence = float(box.conf[0])

        print(f"{class_name} ({confidence:.2f})")

        if class_name in food_calories:
            calories = food_calories[class_name]
            total_calories += calories

            print(f"Estimated Calories : {calories} kcal\n")

print("--------------------------------")
print(f"Estimated Total Calories = {total_calories} kcal")
print("--------------------------------")