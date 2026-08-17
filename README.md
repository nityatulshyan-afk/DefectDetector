# 🔍 Surface Defect Detection System

A **real-time surface defect detection system** built using **YOLOv8 and OpenCV**. The model detects defects such as **cracks, scratches, dents, and rust** from images and live webcam footage.

## 🛠️ Tech Stack

* Python
* YOLOv8 / Ultralytics
* OpenCV
* NumPy

## ⚙️ Process

1. **Dataset Preparation**
   Collected and prepared a labeled dataset of surface defects.

2. **Model Training**
   Trained a YOLOv8 object detection model on the custom dataset.

3. **Model Evaluation**
   Used the trained model weights (`best.pt`) for detection.

4. **Real-Time Detection**
   Integrated the trained model with OpenCV to process webcam frames in real time.

5. **Output**
   Detected defects are displayed with **bounding boxes and class labels**.

## 🎯 Key Highlights

* Custom-trained YOLOv8 model
* Real-time webcam detection
* Multiple defect classes
* Bounding-box visualization
* Practical Computer Vision application

## 🚀 Future Scope

Improve accuracy with a larger dataset and explore deployment through a web interface.
