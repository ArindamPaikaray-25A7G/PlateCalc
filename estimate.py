from ultralytics import YOLO
import numpy as np

# ----------------------------
# Load YOLOv8 Segmentation Model
# ----------------------------
model = YOLO("yolov8n-seg.pt")

# ----------------------------
# Image Path
# ----------------------------
image_path = "images/food.jpg.png"

# ----------------------------
# Run Prediction
# ----------------------------
results = model.predict(
    source=image_path,
    save=False,
    conf=0.25
)

print("\n------ Portion Estimation ------\n")

for result in results:

    if result.masks is None:
        print("No masks detected.")
        continue

    masks = result.masks.data.cpu().numpy()

    for i, mask in enumerate(masks):

        # Count mask pixels
        area = np.sum(mask > 0.5)

        # ----------------------------------------------------
        # Simple heuristic:
        # 1000 pixels ≈ 1 gram
        # (We'll improve this later.)
        # ----------------------------------------------------
        estimated_weight = area / 1000

        print(f"Food Item {i+1}")
        print(f"Mask Area : {area} pixels")
        print(f"Estimated Weight : {estimated_weight:.2f} grams")
        print("-----------------------------------")