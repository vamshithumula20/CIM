import cv2
from ultralytics import YOLO
from twilio.rest import Client
import schedule
import time
from datetime import datetime

# === Twilio Configuration ===
account_sid = 'your_twilio_account_sid'
auth_token = 'your_twilio_auth_token'
twilio_from = '+1234567890'  # Your Twilio phone number
twilio_to = '+0987654321'    # Recipient phone number

# Initialize Twilio client
twilio_client = Client(account_sid, auth_token)

DETECTION_INTERVAL_SECONDS = 10 

# Load YOLOv8 model once
model = YOLO('yolov8n.pt')

def send_sms(message):
    """Send SMS using Twilio"""
    try:
        msg = twilio_client.messages.create(
            body=message,
            from_=twilio_from,
            to=twilio_to
        )
        print(f"[{datetime.now()}] 📩 SMS sent! SID: {msg.sid}")
    except Exception as e:
        print(f"[{datetime.now()}] ❌ SMS failed: {e}")

def detect_person_in_frame(frame):
    """Returns True if person is detected"""
    results = model.predict(frame, conf=0.5, verbose=False)
    for box in results[0].boxes:
        if int(box.cls[0]) == 0:
            return True
    return False

def check_classroom_status():
    """Check if classroom is empty"""
    print(f"[{datetime.now()}] 🔍 Running classroom check...")

    cap = None
    for i in range(5):  # Try 0 to 4 camera indices
        test_cap = cv2.VideoCapture(i)
        if test_cap.isOpened():
            ret, frame = test_cap.read()
            if ret:
                cap = test_cap
                break
        test_cap.release()

    if cap is None:
        print("❌ No camera found.")
        return

    ret, frame = cap.read()
    cap.release()

    if not ret:
        print("❌ Failed to read frame.")
        return

    person_found = detect_person_in_frame(frame)

    if person_found:
        print("✅ Person detected in classroom.")
    else:
        print("🚨 No person found. Sending SMS alert...")
        send_sms("⚠️ Classroom appears empty. Please check if lights and fans are turned off.")

def schedule_loop(interval_seconds):
    print(f"⏳ Scheduling classroom check every {interval_seconds} seconds...")
    schedule.every(interval_seconds).seconds.do(check_classroom_status)

    try:
        while True:
            schedule.run_pending()
            time.sleep(1)
    except KeyboardInterrupt:
        print("\n🛑 Scheduler stopped by user.")


if __name__ == "__main__":
    schedule_loop(DETECTION_INTERVAL_SECONDS)
