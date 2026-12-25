# Import Libraries
from flask import Flask, render_template, request, jsonify, url_for
from ultralytics import YOLO
import cv2
import numpy as np
import os
import uuid

# App Configuration
app = Flask(__name__)

# Folders are found relative to this file, so the site works
# no matter which folder VS Code runs it from
UPLOAD_FOLDER = os.path.join(app.static_folder, "uploads")
RESULT_FOLDER = os.path.join(app.static_folder, "results")
MODEL_PATH = os.path.join(app.root_path, "best.pt")

os.makedirs(UPLOAD_FOLDER, exist_ok=True)
os.makedirs(RESULT_FOLDER, exist_ok=True)

# CLASS NAME → CODE MAP (names must match data.yaml)
CLASS_MAP = {
    "Longitudinal Crack": "D00",
    "Transverse Crack": "D10",
    "Alligator Crack": "D20",
    "Pothole": "D40"
}

# YOLO model, loaded the first time a photo is analyzed
model = None


# Helper Function → Load YOLO Model
def get_model():
    global model

    if model is None and os.path.exists(MODEL_PATH):
        model = YOLO(MODEL_PATH)

    return model


# Helper Function → Count Classes
def count_detections(result):

    counts = {
        "D00": 0,   # Longitudinal
        "D10": 0,   # Transverse
        "D20": 0,   # Alligator
        "D40": 0,   # Pothole
        "OTHER": 0
    }

    for cls in result.boxes.cls.tolist():
        name = result.names[int(cls)]
        counts[CLASS_MAP.get(name, "OTHER")] += 1

    return counts


# Routes
@app.route("/")
def index():
    return render_template("index.html")


# IMAGE PREDICTION
@app.route("/predict_image", methods=["POST"])
def predict_image():

    file = request.files.get("file")

    if file is None or file.filename == "":
        return jsonify({"error": "Please choose a photo first."}), 400

    # Read the photo (None means the file is not a picture we can open)
    data = np.frombuffer(file.read(), np.uint8)
    image = cv2.imdecode(data, cv2.IMREAD_COLOR) if data.size else None

    if image is None:
        return jsonify({
            "error": "This file could not be opened as a photo. Please use a JPG or PNG."
        }), 400

    yolo = get_model()

    if yolo is None:
        return jsonify({
            "error": "No trained model yet. Train the model, then put best.pt next to app.py."
        }), 503

    # Unique filename (avoids overwrite)
    filename = str(uuid.uuid4()) + ".jpg"
    cv2.imwrite(os.path.join(UPLOAD_FOLDER, filename), image)

    # Run YOLO detection
    result = yolo(image)[0]

    # Annotated image
    cv2.imwrite(os.path.join(RESULT_FOLDER, filename), result.plot())

    return jsonify({
        "result_image": url_for("static", filename="results/" + filename),
        "counts": count_detections(result)
    })


# ==========================================
# Run App
# ==========================================
if __name__ == "__main__":
    app.run(debug=True)
