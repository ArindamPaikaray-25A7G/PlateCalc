import streamlit as st
from PIL import Image
from ultralytics import YOLO
from nutrition import get_nutrition

# ----------------------------------------
# Page Configuration
# ----------------------------------------
st.set_page_config(page_title="PlateCalc", page_icon="🍽️")

st.title("🍽️ PlateCalc")
st.subheader("AI Food Calorie Estimator")

# ----------------------------------------
# Load YOLO Model
# ----------------------------------------
model = YOLO("yolov8n-seg.pt")

# ----------------------------------------
# Upload Image
# ----------------------------------------
uploaded_file = st.file_uploader(
    "Upload a food image",
    type=["jpg", "jpeg", "png"]
)

# ----------------------------------------
# Prediction
# ----------------------------------------
if uploaded_file is not None:

    image = Image.open(uploaded_file)

    st.image(
        image,
        caption="Uploaded Image",
        use_container_width=True
    )

    if st.button("Detect Food"):

        results = model.predict(image)

        plotted = results[0].plot()

        st.image(
            plotted,
            caption="Detection Result",
            use_container_width=True
        )

        st.success("Detection Completed!")

        st.subheader("🍽 Detected Food Items")

        names = results[0].names

        total_calories = 0

        for box in results[0].boxes:

            class_id = int(box.cls[0])
            confidence = float(box.conf[0])

            food_name = names[class_id]

            nutrition = get_nutrition(food_name)

            if nutrition is None:
                st.warning(f"No nutrition data found for {food_name}")
                continue

            calories_per_100g = nutrition["calories"]

            estimated_weight = 200 * confidence

            estimated_calories = (
                estimated_weight * calories_per_100g
            ) / 100

            total_calories += estimated_calories

            st.markdown(f"## 🍕 {food_name.title()}")

            col1, col2 = st.columns(2)

            with col1:
                st.metric(
                    "Confidence",
                    f"{confidence:.2f}"
                )

                st.metric(
                    "Weight",
                    f"{estimated_weight:.2f} g"
                )

                st.metric(
                    "Calories",
                    f"{estimated_calories:.2f} kcal"
                )

            with col2:
                st.metric(
                    "Protein",
                    f"{nutrition['protein']} g"
                )

                st.metric(
                    "Fat",
                    f"{nutrition['fat']} g"
                )

                st.metric(
                    "Carbs",
                    f"{nutrition['carbs']} g"
                )

            st.divider()

        st.header("🔥 Meal Summary")

        st.metric(
            "Total Calories",
            f"{total_calories:.2f} kcal"
        )