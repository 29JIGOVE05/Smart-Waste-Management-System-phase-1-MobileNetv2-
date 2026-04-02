from flask import Flask, request, jsonify,render_template
import os
from datetime import datetime
from ai_model import classify
from db import insert_report
from email_service import send_email

app = Flask(__name__)

UPLOAD_FOLDER = "uploads"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)
@app.route('/')
def home():
    return render_template("wastemanagement.html")

@app.route('/upload', methods=['POST'])
def upload():
    # Get images
    images = request.files.getlist("images")
    if len(images) == 0:
        return jsonify({"error": "No images uploaded"}), 400
    
    saved_paths = []
    for image in images:
        file_path = os.path.join(UPLOAD_FOLDER, image.filename)
        image.save(file_path)
        saved_paths.append(file_path)

    # Get other data
    latitude = request.form.get("latitude")
    longitude = request.form.get("longitude")
    waste_size = request.form.get("waste_size")
    urgency = request.form.get("urgency")
    name = request.form.get("name")
    phone = request.form.get("phone")

    print("Received Data:")
    print("Location:", latitude, longitude)
    print("Images:", saved_paths)
    
    results = []

    for path in saved_paths:
        result = classify(path)
        results.append(result)

    # Take first result (or average later)
    total_bio = 0
    total_non_bio = 0
    total_medical = 0

    for r in results:
        total_bio += r["bio"]
        total_non_bio += r["non_bio"]
        total_medical += r["medical"]

    n = len(results)

    avg_bio = total_bio / n
    avg_non_bio = total_non_bio / n
    avg_medical = total_medical / n

    # final waste type
    if avg_non_bio >= avg_bio and avg_non_bio >= avg_medical:
        final_type = "Non-Biodegradable Waste"
    elif avg_bio >= avg_non_bio and avg_bio >= avg_medical:
        final_type = "Biodegradable Waste"
    else:
        final_type = "Medical Waste"

    # combined result
    final_result = {
        "type": final_type,
        "confidence": float(round(max(avg_bio, avg_non_bio, avg_medical), 2)),
        "bio": float(round(avg_bio, 2)),
        "non_bio": float(round(avg_non_bio, 2)),
        "medical": float(round(avg_medical, 2))
    }
    # Add tracking number
    from datetime import datetime
    final_result["tracking_number"] = "SWM" + datetime.now().strftime("%H%M%S")
    print("FINAL RESULT:", final_result)
    
    insert_report({
        "tracking_number": final_result["tracking_number"],
        "latitude": latitude,
        "longitude": longitude,
        "type": final_result["type"],
        "confidence": final_result["confidence"],
        "bio": final_result["bio"],
        "non_bio": final_result["non_bio"],
        "medical": final_result["medical"],
        "waste_size": waste_size,
        "urgency": urgency,
        "name": name,
        "phone": phone
    })
    
    send_email({
        "tracking_number": final_result["tracking_number"],
        "latitude": latitude,
        "longitude": longitude,
        "type": final_result["type"],
        "confidence": final_result["confidence"],
        "bio": final_result["bio"],
        "non_bio": final_result["non_bio"],
        "medical": final_result["medical"]
    })

    return jsonify(final_result)

if __name__ == "__main__":
    app.run(debug=True)