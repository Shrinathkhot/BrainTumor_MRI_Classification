from flask import Flask, render_template, request
from werkzeug.utils import secure_filename
from tensorflow.keras.models import load_model
from tensorflow.keras.preprocessing import image
import tensorflow as tf
import numpy as np
import os

app = Flask(__name__)

# -----------------------------
# Configuration
# -----------------------------

UPLOAD_FOLDER = "static/uploads"
ALLOWED_EXTENSIONS = {"jpg", "jpeg", "png"}

os.makedirs(UPLOAD_FOLDER, exist_ok=True)
app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER

# -----------------------------
# Load Trained Model
# -----------------------------

model = load_model("brain_tumor_model.keras")

# IMPORTANT:
# This order must match train_ds.class_names
class_names = [
    "Glioma",
    "Meningioma",
    "No Tumor",
    "Pituitary"
]

# -----------------------------
# Disease Information
# -----------------------------

disease_info = {
    "Glioma": {
        "about": "Glioma is a type of tumor that develops from glial cells in the brain.",
        "symptoms": "Possible symptoms include headaches, seizures, vision problems, and changes in brain function."
    },
    "Meningioma": {
        "about": "Meningioma is a tumor that develops in the membranes surrounding the brain and spinal cord.",
        "symptoms": "Possible symptoms include headaches, vision problems, seizures, and memory or concentration difficulties."
    },
    "No Tumor": {
        "about": "The model did not identify a tumor pattern belonging to the tumor classes it was trained to recognize.",
        "symptoms": "No tumor was detected by the model in the uploaded MRI image."
    },
    "Pituitary": {
        "about": "A pituitary tumor develops in the pituitary gland, which plays an important role in hormone regulation.",
        "symptoms": "Possible symptoms include headaches, vision changes, and problems related to hormone levels."
    }
}

# -----------------------------
# Check File Type
# -----------------------------

def allowed_file(filename):
    return (
        "." in filename and
        filename.rsplit(".", 1)[1].lower() in ALLOWED_EXTENSIONS
    )

# -----------------------------
# Home Page
# -----------------------------

@app.route("/")
def home():
    return render_template("index.html")

# -----------------------------
# Prediction
# -----------------------------

@app.route("/predict", methods=["POST"])
def predict():

    if "file" not in request.files:
        return render_template(
            "index.html",
            error="Please select an MRI image."
        )

    file = request.files["file"]

    if file.filename == "":
        return render_template(
            "index.html",
            error="Please select an MRI image."
        )

    if not allowed_file(file.filename):
        return render_template(
            "index.html",
            error="Please upload a JPG, JPEG, or PNG image."
        )

    # Secure filename
    filename = secure_filename(file.filename)

    filepath = os.path.join(
        app.config["UPLOAD_FOLDER"],
        filename
    )

    file.save(filepath)

    # -------------------------
    # Image Preprocessing
    # -------------------------

    img = image.load_img(
        filepath,
        target_size=(224, 224)
    )

    img = image.img_to_array(img)
    img = np.expand_dims(img, axis=0)

    # MobileNetV2 preprocessing
    img = tf.keras.applications.mobilenet_v2.preprocess_input(img)

    # -------------------------
    # Model Prediction
    # -------------------------

    predictions = model.predict(img, verbose=0)[0]

    predicted_index = int(np.argmax(predictions))

    predicted_class = class_names[predicted_index]

    confidence = round(
        float(predictions[predicted_index] * 100),
        2
    )

    # -------------------------
    # Disease Information
    # -------------------------

    info = disease_info[predicted_class]

    # Relative path used by result.html
    image_path = "uploads/" + filename

    return render_template(
        "result.html",
        image=image_path,
        prediction=predicted_class,
        confidence=confidence,
        about=info["about"],
        symptoms=info["symptoms"]
    )

# -----------------------------
# Run Application
# -----------------------------

if __name__ == "__main__":
    app.run(debug=True)