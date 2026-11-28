# Visual Road Damage Detection

## Project Overview

This project aims to develop a Python-based web application that automatically detects and classifies road damage from uploaded images and videos. The system will use YOLO11n for object detection, OpenCV for image and video processing, and Flask for web application development.

The main objective is to support road inspection and maintenance planning by providing automated road damage detection and clear visual results.

## Proposed Features

- Image and video upload
- Automatic road damage detection
- Classification of four types of road damage:
  - Potholes
  - Longitudinal cracks
  - Transverse cracks
  - Alligator cracks
- Bounding boxes and class labels
- Damage counting by category
- Input file validation
- User-friendly web interface
- Visual detection results and summary

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| YOLO11n | Object detection and classification |
| OpenCV | Image and video processing |
| Flask | Web application development |

## Proposed Methodology

### Model Development Workflow

1. Dataset collection
2. Data preprocessing and validation
3. Annotation conversion to YOLO format
4. Dataset splitting (Training, Validation, and Testing)
5. YOLO11n model training using transfer learning
6. Model validation and evaluation

### Application and Detection Workflow

1. Upload an image or video
2. Validate the uploaded file
3. Process the input using OpenCV
4. Detect road damage using the trained YOLO11n model
5. Filter predictions
6. Draw bounding boxes and labels
7. Count detected damage by category
8. Display detection results

## Team Members

| Name | Student ID |
|---|---|
| Nushrat Binta Kamal Tisha | 233014512 |
| Adrija Barua Tupa | 233017112 |
| Senjuti Barua | 233017212 |

## Course Information

- **Course Code:** CSE 466.5
- **Course Title:** Python Project
- **Section:** 05
- **University:** East Delta University
- **Course Instructor:** Sourav Adhikary

## Future Improvements

- GPS-based damage location tracking
- Object tracking
- Damage severity assessment
- Automatic report generation

## Project Status

Currently in the initial planning and development phase.
