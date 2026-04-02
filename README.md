**Smart Waste Management System**
# ♻️ Smart Waste Management System (SWMS)

A web-based application that allows users to **report illegal waste dumping** by uploading photos. 
The system uses AI to automatically classify the type of waste and notifies the concerned authorities via email.

---

## 🌟 Features

- Upload waste images for AI-based classification
- Automatically detects waste type: **Biodegradable**, **Non-Biodegradable**, or **Medical**
- Captures GPS location of the waste site
- Generates a unique **tracking number** for each report
- Sends an email alert to authorities after each submission
- Stores all reports in a MySQL database

---

## 🛠️ Tech Stack

| Layer      | Technology                        |
|------------|-----------------------------------|
| Frontend   | HTML, CSS, JavaScript             |
| Backend    | Python (Flask)                    |
| AI Model   | TensorFlow / MobileNetV2 (ImageNet) |
| Database   | MySQL                             |
| Email      | SMTP (Gmail)                      |

---

## 📁 Project Structure

```
SWMS/
├── app.py               # Main Flask app — handles routes and logic
├── ai_model.py          # AI classification using MobileNetV2
├── db.py                # MySQL database connection and insert
├── email_service.py     # Sends email alert to authorities
├── evaluate.py          # Accuracy evaluation script
├── templates/
│   └── wastemanagement.html   # Main web page
├── static/
│   ├── wastemanagement.css    # Styling
│   └── wastemanagement.js     # Frontend logic
```

---

## 🚀 Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/your-username/SWMS.git
cd SWMS
```

### 2. Install dependencies

```bash
pip install flask tensorflow mysql-connector-python
```

### 3. Set up the database

Create a MySQL database named `smart_waste_management_system` and add a `reports` table:

```sql
CREATE TABLE reports (
    id INT AUTO_INCREMENT PRIMARY KEY,
    tracking_number VARCHAR(20),
    latitude VARCHAR(50),
    longitude VARCHAR(50),
    waste_type VARCHAR(50),
    confidence FLOAT,
    bio FLOAT,
    non_bio FLOAT,
    medical FLOAT,
    waste_size VARCHAR(30),
    urgency VARCHAR(30),
    name VARCHAR(100),
    phone VARCHAR(20)
);
```

### 4. Configure credentials

Update `db.py` with your MySQL credentials and `email_service.py` with your Gmail credentials.

> ⚠️ **Note:** Do not commit real passwords to GitHub. Use environment variables instead.

### 5. Run the app

```bash
python app.py
```

Then open your browser and go to: `http://localhost:5000`

---

## 🧠 How the AI Works

The app uses **MobileNetV2** (pre-trained on ImageNet) to analyze uploaded images. Based on detected objects, it scores each image across three waste categories:

- **Biodegradable** — food items, fruits, vegetables
- **Non-Biodegradable** — bottles, plastics, glass containers
- **Medical** — masks, gloves, syringes

If multiple images are uploaded, the scores are averaged and the dominant category is selected as the final waste type.

---

## 📊 Evaluating Accuracy

To test the model accuracy on your own images:

```bash
python evaluate.py
```

Place test images in a `test image/` folder with subfolders: `bio/`, `non_bio/`, and `medical/`.

---

## 📬 Email Notifications

After each report, an automated email is sent to the configured authority email with:
- Tracking number
- GPS coordinates
- Detected waste type & confidence scores

---
