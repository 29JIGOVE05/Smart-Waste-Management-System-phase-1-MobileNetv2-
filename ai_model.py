import numpy as np
from tensorflow.keras.applications.mobilenet_v2 import MobileNetV2, preprocess_input, decode_predictions
from tensorflow.keras.preprocessing import image

model = MobileNetV2(weights='imagenet')

def classify(image_path):
    img = image.load_img(image_path, target_size=(224, 224))
    img_array = image.img_to_array(img)
    img_array = np.expand_dims(img_array, axis=0)
    img_array = preprocess_input(img_array)

    preds = model.predict(img_array)

    # Get TOP 3 predictions
    decoded = decode_predictions(preds, top=1)[0]

    bio = 0
    non_bio = 0
    medical = 0

    #print("\nDetected objects:")

    for item in decoded:
        label = item[1]
        confidence = item[2] * 100

        #print(label, "→", round(confidence, 2), "%")

        # Mapping logic
        if any(word in label for word in ["banana", "apple", "food", "vegetable"]):
            bio += confidence

        elif any(word in label for word in ["bottle", "plastic", "container", "glass", "wine", "beer"]):
            non_bio += confidence

        elif any(word in label for word in ["mask", "glove", "syringe"]):
            medical += confidence

        else:
            # Treat unknown as mixed non-bio
            non_bio += confidence * 0.5
            bio += confidence * 0.3
            medical += confidence * 0.2

    total = bio + non_bio + medical

    if total == 0:
        return {
            "type": "Unknown",
            "confidence": 0,
            "bio": 0,
            "non_bio": 0,
            "medical": 0
        }

    # Normalizing
    bio = (bio / total) * 100
    non_bio = (non_bio / total) * 100
    medical = (medical / total) * 100

    # Decide dominant type
    if non_bio >= bio and non_bio >= medical:
        waste_type = "Non-Biodegradable Waste"
    elif bio >= non_bio and bio >= medical:
        waste_type = "Biodegradable Waste"
    else:
        waste_type = "Medical Waste"

    return {
        "type": waste_type,
        "confidence": float(round(max(bio, non_bio, medical), 2)),
        "bio": float(round(bio, 2)),
        "non_bio": float(round(non_bio, 2)),
        "medical": float(round(medical, 2))
    }