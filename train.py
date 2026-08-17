from ultralytics import YOLO

# Load pretrained YOLOv8 nano model
model = YOLO("yolov8n.pt")

# Train on your dataset
model.train(
    data="dataset/data.yaml",
    epochs=5,
    imgsz=640
)