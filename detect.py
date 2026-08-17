import cv2
from ultralytics import YOLO

#loading the trained model
model = YOLO("runs/detect/train/weights/best.pt")

#open webcam
cap = cv2.VideoCapture(0)

while True : 
    ret , frame = cap.read()

    if not ret:
        break

    #run detectioqn on the frame
    results = model(frame)

    #draw predictions on the frame
    annotated_frame= results[0].plot()

    cv2.imshow("Surface Defect Detection",annotated_frame)

    #quit when q is pressed
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()


