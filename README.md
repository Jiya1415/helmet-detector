# Helmet Detector

**Live demo:** https://helmet-detector-mhnyzb4uqujqfmh8wzpy8a.streamlit.app/

A web app that detects "With Helmet" and "Without Helmet" in photos.
## Tech used
Python, YOLOv5, PyTorch, Streamlit, Google Colab

## What I did
- Trained YOLOv5s on a helmet dataset using a Colab GPU
- Split the dataset into training and validation sets
- Built a Streamlit app for photo uploads

## Run
    pip install -r requirements.txt
    streamlit run app.py

## Limitations
The dataset is small, so the model can make mistakes.

## Credits
- Based on Ultralytics YOLOv5 (AGPL-3.0): https://github.com/ultralytics/yolov5
- Dataset: "Helmet detection" by Zeeshan, Roboflow Universe, CC BY 4.0: https://universe.roboflow.com/zeeshan-roidd/helmet-detection-k8mik
- License link: https://creativecommons.org/licenses/by/4.0/
- Dataset change: split into training and validation sets
