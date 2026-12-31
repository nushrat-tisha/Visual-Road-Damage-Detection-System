
from flask import Flask, render_template, request, jsonify, url_for
from ultralytics import YOLO
import cv2
import numpy as np
import os
import uuid


app = Flask(__name__)


UPLOAD_FOLDER = os.path.join(app.static_folder, "uploads")
RESULT_FOLDER = os.path.join(app.static_folder, "results")
MODEL_PATH = os.path.join(app.root_path, "best.pt")

os.makedirs(UPLOAD_FOLDER, exist_ok=True)
os.makedirs(RESULT_FOLDER, exist_ok=True)


model = None


def get_model():
    global model

    if model is None and os.path.exists(MODEL_PATH):
        model = YOLO(MODEL_PATH)

    return model



def pothole_classes(yolo):
    return [
        number for number, name in yolo.names.items()
        if name.strip().lower().startswith("pothole")
    ]



@app.route("/")
def index():
    return render_template("index.html")


# IMAGE PREDICTION
@app.route("/predict_image", methods=["POST"])
def predict_image():

    file = request.files.get("file")

    if file is None or file.filename == "":
        return jsonify({"error": "Please choose a photo first."}), 400

    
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

    potholes = pothole_classes(yolo)

    if not potholes:
        return jsonify({
            "error": "This best.pt has no pothole class. Please use your pothole model."
        }), 503

    
    filename = str(uuid.uuid4()) + ".jpg"
    cv2.imwrite(os.path.join(UPLOAD_FOLDER, filename), image)

  
    result = yolo(image, classes=potholes)[0]

  
    cv2.imwrite(os.path.join(RESULT_FOLDER, filename), result.plot())

    return jsonify({
        "result_image": url_for("static", filename="results/" + filename),
        "potholes": len(result.boxes)
    })


#Run App

if __name__ == "__main__":
    app.run(debug=True)
