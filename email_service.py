import smtplib
from email.mime.text import MIMEText

def send_email(report):
    sender_email = "29jigove05@gmail.com"
    receiver_email = "smartwaste35@gmail.com"
    password = "ztjs hvpq ulud ytyg"

    subject = "New Waste Report Submitted"

    body = f"""
    A new waste report has been submitted.

    Tracking Number: {report['tracking_number']}
    Location: {report['latitude']}, {report['longitude']}

    Waste Type: {report['type']}
    Confidence: {report['confidence']}%

    Biodegradable: {report['bio']}%
    Non-Biodegradable: {report['non_bio']}%
    Medical: {report['medical']}%

    Please take necessary action.
    """

    msg = MIMEText(body)
    msg['Subject'] = subject
    msg['From'] = sender_email
    msg['To'] = receiver_email

    try:
        server = smtplib.SMTP('smtp.gmail.com', 587)
        server.starttls()
        server.login(sender_email, password)
        server.send_message(msg)
        server.quit()
        print("Email sent successfully")
    except Exception as e:
        print("Email failed:", e)