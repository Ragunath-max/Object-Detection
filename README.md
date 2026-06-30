# Object Detection using YOLOv8

## Project Overview
This project uses the YOLOv8 (You Only Look Once) deep learning model to detect multiple objects in an image. The model identifies objects, draws bounding boxes, and displays the detected object names with confidence scores.

## Technologies Used
- Python
- YOLOv8 (Ultralytics)
- OpenCV
- Matplotlib

## Dataset
A sample image is used for object detection. The pre-trained YOLOv8 model is capable of detecting 80 different object classes from the COCO dataset.

## Algorithm
YOLOv8 (You Only Look Once Version 8)

## Features
- Detects multiple objects in a single image
- Displays object labels with confidence scores
- Draws bounding boxes around detected objects
- Fast and accurate object detection
- Supports real-time detection with custom images

> **Note:** The `yolov8n.pt` model file is automatically downloaded by Ultralytics during the first execution and is not included in this repository.

## Output
The model successfully detects objects in the input image.

Example Detection:
- Person
- Bus
- Stop Sign

The detected objects are displayed with bounding boxes and confidence scores.

## Internship Details
- Company: CodeTech IT Solutions Pvt. Ltd.
- Domain: Artificial Intelligence
- Intern ID: CITS5193
- Duration: 4 Weeks

## Future Enhancements
- Real-time object detection using webcam
- Video object detection
- Custom object detection with user-trained datasets
- Deployment using Streamlit or Flask