from ultralytics import YOLO

#loading the trained model
model = YOLO("runs/detect/train/weights/best.pt")

#test on one image 
results =model("test.jpg")

#display the result
results[0].save("result.jpg")
print("Result saved as result.jpg")