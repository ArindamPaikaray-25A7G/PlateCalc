# 🍽️ PlateCalc

> **An AI-powered Food Calorie Estimation System built using YOLOv8 Segmentation, OpenCV, Streamlit, and the USDA FoodData Central API.**

PlateCalc detects food items from an image, estimates their quantity using segmentation masks, retrieves nutritional information from the USDA FoodData Central API, and computes the approximate calorie content of the meal.

---

># 📸 Demo

## Input Image

The user uploads a food image for analysis.

![Input Image](assets/input.png)

---

## Detection Result

YOLOv8 Segmentation detects the food item and generates the segmentation mask.

![Detection Result](assets/detection.png)

---

## Sample Results

### Result 1

![Result 1](assets/result1.png)

### Result 2

![Result 2](assets/result2.png)

### Result 3

![Result 3](assets/result3.png)

---

The application estimates:

- 🍽️ Food item(s)
- 📏 Portion size
- ⚖️ Estimated weight
- 🔥 Calories
- 🥩 Protein
- 🧈 Fat
- 🌾 Carbohydrates
## Nutrition Summary

*(Insert screenshot showing calorie cards)*

---

# ✨ Features

- 🍕 Food Detection using YOLOv8 Segmentation
- 🎯 Segmentation Mask Generation
- 📏 Portion Size Estimation
- ⚖️ Approximate Weight Estimation
- 🔥 Calorie Estimation
- 🥗 Nutrition Information
  - Protein
  - Fat
  - Carbohydrates
- 🌐 Interactive Streamlit Web Interface
- 📦 USDA FoodData Central API Integration

---

# 🛠️ Tech Stack

- Python
- YOLOv8 (Ultralytics)
- Streamlit
- OpenCV
- NumPy
- Pillow
- Requests
- USDA FoodData Central API

---

# 📂 Project Structure

```text
PlateCalc
│
├── app.py
├── predict.py
├── estimate.py
├── calories.py
├── nutrition.py
├── requirements.txt
├── images/
├── dataset/
└── README.md
```

---

# ⚙️ Installation

Clone the repository

```bash
git clone https://github.com/ArindamPaikaray-25A7G/PlateCalc.git
```

Move into the project

```bash
cd PlateCalc
```

Install dependencies

```bash
pip install -r requirements.txt
```

Run the application

```bash
streamlit run app.py
```

---

# 🔄 Workflow

```
Input Image
      │
      ▼
YOLOv8 Segmentation
      │
      ▼
Food Detection
      │
      ▼
Mask Processing
      │
      ▼
Portion Size Estimation
      │
      ▼
Weight Estimation
      │
      ▼
USDA FoodData API
      │
      ▼
Nutrition Information
      │
      ▼
Calorie Calculation
      │
      ▼
Final Results
```

---

# 📊 Example Output

For every detected food item, PlateCalc displays:

- Confidence Score
- Estimated Weight
- Calories
- Protein
- Fat
- Carbohydrates

It also generates an overall meal summary.

---

# ⚠️ Current Limitations

- The current implementation uses the pretrained **YOLOv8-Seg** model for inference and has **not been fine-tuned on the FoodSeg103 dataset**.
- FoodSeg103 is a **semantic segmentation** dataset, whereas YOLOv8-Seg is designed for **instance segmentation**. Converting the dataset into the required annotation format requires a dedicated and verified conversion pipeline to preserve annotation correctness.
- Portion estimation is based on image segmentation and heuristic weight estimation, so calorie values are approximate.
- Prediction accuracy depends on image quality, lighting conditions, and camera angle.
---

# 🚀 Future Improvements

- Fine-tune YOLOv8-Seg on FoodSeg103 using a verified semantic-to-instance annotation conversion pipeline.
- Improve portion estimation using depth estimation or multiple camera views.
- Support a wider variety of cuisines and regional foods.
- Deploy the application as a cloud-hosted web application.
- Optimize inference speed for mobile devices.

---

# 📚 Learning Outcomes

This project helped me learn:

- Computer Vision
- Image Segmentation
- OpenCV
- Streamlit
- REST APIs
- Git & GitHub
- End-to-end AI application development

---

# 👨‍💻 Author

**Arindam Paikaray**

B.Tech Undergraduate

BITS Pilani, Goa Campus

---

# ⭐ If you found this project interesting, consider starring the repository.