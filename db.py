import mysql.connector

def get_connection():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="jibinvibin",
        database="smart_waste_management_system"
    )


def insert_report(data):
    db = get_connection()
    cursor = db.cursor()

    query = """
    INSERT INTO reports 
    (tracking_number, latitude, longitude, waste_type, confidence, bio, non_bio, medical, waste_size, urgency, name, phone)
    VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
    """

    values = (
        data["tracking_number"],
        data["latitude"],
        data["longitude"],
        data["type"],
        data["confidence"],
        data["bio"],
        data["non_bio"],
        data["medical"],
        data["waste_size"],
        data["urgency"],
        data["name"],
        data["phone"]
    )

    cursor.execute(query, values)
    db.commit()

    cursor.close()
    db.close()