
import tensorflow as tf
import numpy as np
import json
from pathlib import Path

# =====================================
# 1. PROJECT PATHS
# =====================================

PROJECT_DIR = Path(__file__).resolve().parent.parent

MODEL_PATH = (
    PROJECT_DIR / "model" / "model" /
    "saved_model" / "flora_model.keras"
)

CLASS_NAMES_PATH = (
    PROJECT_DIR / "model" / "model" /
    "saved_model" / "class_names.json"
)

# Upload folder (singular: upload)
IMAGE_PATH = PROJECT_DIR / "uploads" / "test_leaf.JPG"


# =====================================
# 2. LOAD MODEL
# =====================================

print("Loading FloraSense AI model...")

model = tf.keras.models.load_model(MODEL_PATH)

with open(CLASS_NAMES_PATH, "r") as file:
    class_names = json.load(file)

print("Model loaded successfully!")
print("Number of classes:", len(class_names))


# =====================================
# 3. TOP 3 PREDICTION FUNCTION
# =====================================

def predict_plant(image_path):

    # Load image
    img = tf.keras.utils.load_img(
        image_path,
        target_size=(224, 224),
        color_mode="rgb"
    )

    # Convert image to array
    img_array = tf.keras.utils.img_to_array(img)

    # Add batch dimension
    img_array = tf.expand_dims(img_array, 0)

    # Model prediction
    predictions = model.predict(img_array, verbose=0)[0]

    # Get indexes of the 3 highest predictions
    top_indices = np.argsort(predictions)[-3:][::-1]

    # Prepare Top 3 results
    results = []

    for index in top_indices:

        disease = class_names[int(index)]

        confidence = float(predictions[index]) * 100

        results.append({
            "disease": disease,
            "confidence": round(confidence, 2)
        })

    return results


# =====================================
# 4. DISPLAY RESULTS
# =====================================

if __name__ == "__main__":

    if not IMAGE_PATH.exists():

        print("Image not found:", IMAGE_PATH)

    else:

        results = predict_plant(IMAGE_PATH)

        print("\n🌿 FLORASENSE AI - TOP 3 PREDICTIONS")
        print("------------------------------------")

        for i, result in enumerate(results, start=1):

            print(f"\nRank {i}")

            print("Disease:", result["disease"])

            print("Confidence:",
                  f'{result["confidence"]:.2f}%')


