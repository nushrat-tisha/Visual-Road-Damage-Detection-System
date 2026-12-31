# Visual Road Damage Detection

## Project Overview

This project aims to develop a Python-based web application that automatically detects and classifies road damage from uploaded images. The system will use YOLO11s for object detection, OpenCV for image processing, and Flask for web application development.

The main objective is to support road inspection and maintenance planning by providing automated road damage detection and clear visual results.
## Website Screenshots

### Homepage & Image Upload Page
![Home and Upload Page](screenshots/Home%20%26%20upload%20page.jpeg)

### Road Damage Detection Result
![Detection Result](screenshots/detection%20result.jpeg)

## Implemented Features

- Image upload
- Automatic road damage detection
- Pothole & crack detection
- Bounding boxes and class labels
- Input file validation
- User-friendly web interface
- Visual detection results and summary

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| YOLO11s | Object detection and classification |
| OpenCV, NumPy  | Image processing |
| Flask | Web application development |
| HTML, CSS, JavaScript | Website frontend |
| Google Colab (T4 GPU) | Model training |
## Datasets

| Dataset | Content |
|---|---|
| [Pothole Detection (Roboflow)](https://universe.roboflow.com/shamrat-sir-data-paper/pothole-detection-ykru6) | Bangladesh road photos |
| [Water-Filled and Dry Potholes (Mendeley Data)](https://data.mendeley.com/datasets/tp95cdvgm8/1) | Pothole photos |

Both datasets have a CC BY 4.0 licence. They are not included in this repository because of their size.

## Proposed Methodology

### Model Development Workflow

1. Dataset collection
2. Data preprocessing and validation
3. Annotation conversion to YOLO format
4. Dataset splitting (Training, Validation, and Testing)
5. YOLO11s model training using transfer learning
6. Evaluation on 199 separate test photos

### Application and Detection Workflow

1. Upload an image
2. Validate the uploaded file
3. Process the input using OpenCV
4. Detect road damage using the trained YOLO11s model
5. Filter predictions
6. Draw bounding boxes and labels
7. Display detection results
## Results

Results on the 199 test photos at a confidence limit of 25%:

| Metric | Whole photos | Single potholes |
|---|---|---|
| Accuracy | 98.5% | Not applicable |
| Precision | 99.2% | 78.0% |
| Recall | 98.5% | 67.2% |
| F1-score | 98.9% | 72.2% |
"Whole photos" means deciding if a photo has a pothole. "Single potholes" means finding each pothole in the photo.
## How to Run

1. Install the required dependencies:

   pip install -r requirements.txt

2. Run the application:

   python app.py

3. Open your browser and visit:

   http://127.0.0.1:5000
## Limitations

- The model detects potholes only, not cracks.
- It can miss shallow potholes with unclear edges.
- It can give false results on photos that do not show a road.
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

- One model for both potholes and cracks
- Training photos from Chattogram streets
- Damage severity assessment
- GPS-based damage location
- Automatic report generation
## Project Status

Completed. The website and the trained model are working.



