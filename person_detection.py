import cv2
import time
from ultralytics import YOLO

# Load YOLOv8 model (will auto-download on first run)
print("🔄 Loading YOLO model...")
model = YOLO('yolov8n.pt')  # Nano version - fast and lightweight
print("✅ Model loaded!")

def find_camera():
    """Find available camera"""
    print("🔍 Looking for camera...")
    for i in range(5):
        cap = cv2.VideoCapture(i)
        if cap.isOpened():
            ret, frame = cap.read()
            if ret:
                print(f"✅ Found camera at index {i}")
                return cap
        cap.release()
    return None

def detect_person_simple(frame):
    """Simple person detection - returns True/False"""
    results = model.predict(frame, verbose=False, conf=0.5)

    # Check if any detection is a person (class 0 = person in COCO dataset)
    for box in results[0].boxes:
        if int(box.cls[0]) == 0:  # Person class
            return True
    return False

# Initialize camera
cap = find_camera()
if cap is None:
    print("❌ No camera found!")
    print("Solutions:")
    print("- Connect a USB webcam")
    print("- Check if other apps are using camera")
    print("- Try running as administrator")
else:
    # Set reasonable resolution
    cap.set(cv2.CAP_PROP_FRAME_WIDTH, 640)
    cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 480)

    print("🚀 Starting person detection...")
    print("📹 Camera feed will open shortly")
    print("Press 'q' to quit")

    # Detection variables
    person_present = False
    last_detection_time = 0
    detection_interval = 5  # Check every 0.5 seconds

    try:
        while True:
            # Read frame from camera
            ret, frame = cap.read()
            if not ret:
                print("❌ Failed to read from camera")
                break

            current_time = time.time()

            # Run detection every 0.5 seconds (to save processing power)
            if current_time - last_detection_time > detection_interval:
                person_present = detect_person_simple(frame)
                last_detection_time = current_time

            # Display result on frame
            if person_present:
                # Person detected - Green background
                status_text = "PERSON DETECTED"
                color = (0, 255, 0)  # Green
                bg_color = (0, 200, 0)  # Green background
            else:
                # No person - Red background
                status_text = "NO PERSON"
                color = (0, 0, 255)  # Red
                bg_color = (0, 0, 200)  # Red background

            # Draw status background
            cv2.rectangle(frame, (10, 10), (300, 60), bg_color, -1)
            cv2.rectangle(frame, (10, 10), (300, 60), (255, 255, 255), 2)

            # Draw status text
            cv2.putText(frame, status_text, (20, 40),
                       cv2.FONT_HERSHEY_SIMPLEX, 0.8, (255, 255, 255), 2)

            # Add instructions
            cv2.putText(frame, "Press 'q' to quit", (10, frame.shape[0] - 10),
                       cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 255, 255), 1)

            # Show frame
            cv2.imshow('Person Detector', frame)

            # Print status to console
            if current_time - last_detection_time < 0.1:  # Just detected
                print(f"🔍 Status: {'✅ PERSON FOUND' if person_present else '❌ NO PERSON'}")


            # Check for quit
            if cv2.waitKey(1) & 0xFF == ord('q'):
                break

    except KeyboardInterrupt:
        print("\n🛑 Stopped by user")

    except Exception as e:
        print(f"❌ Error: {e}")

    finally:
        # Cleanup
        cap.release()
        cv2.destroyAllWindows()
        print("✅ Camera released and windows closed")
        print("👋 Goodbye!")