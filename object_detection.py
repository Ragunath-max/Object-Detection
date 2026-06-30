from ultralytics import YOLO
import cv2
import matplotlib.pyplot as plt

# Load YOLOv8 Model
model = YOLO("yolov8n.pt")

# Predict
results = model("test.jpg")

# Save Output
results[0].save(filename="output.png")

# Read Image
img = cv2.imread("output.png")
img = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)

# Display
plt.imshow(img)
plt.axis("off")
plt.title("Object Detection using YOLOv8")
plt.show()

print("Object Detection Completed Successfully!")