import streamlit as st
from ultralytics import YOLO
from PIL import Image
import numpy as np
import cv2
import os

st.set_page_config(page_title="IoT Object Detection", layout="wide")

st.title("🚀 IoT ML Model - Object Detection")
st.markdown("""
Upload an image to run inference using one of our trained YOLO models.
""")

# Model selection
model_options = {
    "YOLOv8s (Baseline)": "models/yolov8s_best.pt",
    "YOLOv8n (Nano v3)": "models/yolov8n_best.pt",
    "YOLOv9n (Nano v3)": "models/yolov9n_best.pt",
    "YOLOv10n (Nano v1)": "models/yolov10n_best.pt"
}

# Filter out missing models
available_models = {name: path for name, path in model_options.items() if os.path.exists(path)}

if not available_models:
    st.error("No trained models found in the `models/` directory. Please ensure models are trained and copied correctly.")
else:
    selected_model_name = st.sidebar.selectbox("Select Model", list(available_models.keys()))
    model_path = available_models[selected_model_name]

    # Load model
    @st.cache_resource
    def load_model(path):
        return YOLO(path)

    model = load_model(model_path)

    # File uploader
    uploaded_file = st.sidebar.file_uploader("Choose an image...", type=["jpg", "jpeg", "png"])

    if uploaded_file is not None:
        image = Image.open(uploaded_file)
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.subheader("Input Image")
            st.image(image, use_container_width=True)
            
        with col2:
            st.subheader("Detection Results")
            # Run inference
            results = model(image)
            
            # Plot results
            res_plotted = results[0].plot()
            st.image(res_plotted, caption='Detected Objects', use_container_width=True)
            
            # Display detection info
            st.write(f"Detected {len(results[0].boxes)} objects.")
            for box in results[0].boxes:
                label = model.names[int(box.cls)]
                conf = float(box.conf)
                st.write(f"- **{label}**: {conf:.2f}")

st.sidebar.markdown("---")
st.sidebar.info("Developed for IoT ML Object Detection Project.")
