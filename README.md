# Classroom Monitoring System 🏫

An automated person detection system that monitors classrooms and sends SMS alerts when the room appears empty, helping to ensure lights and fans are turned off for energy conservation.

## 🎯 Features

- **Real-time Person Detection** using YOLOv8 computer vision model
- **Automated SMS Notifications** via Twilio when classroom is empty
- **Scheduled Monitoring** with configurable intervals (default: 10 seconds)
- **Multi-camera Support** with automatic camera detection
- **Error Handling** for camera failures and SMS issues
- **Timestamped Logging** for monitoring system activity

## 🛠️ Prerequisites

- Python 3.7+
- Webcam or connected camera
- Twilio account with SMS capabilities
- Internet connection for SMS notifications

## 📦 Installation

1. **Clone the repository**

   ```bash
   git clone <repository-url>
   cd CIM
   ```

2. **Create virtual environment** (recommended)

   ```bash
   python -m venv yolovenv
   # On Windows
   yolovenv\Scripts\activate
   # On macOS/Linux
   source yolovenv/bin/activate
   ```

3. **Install required packages**

   ```bash
   pip install ultralytics opencv-python twilio schedule
   ```

4. **Download YOLOv8 model**
   The `yolov8n.pt` model file should be in the project directory. If not present, it will be automatically downloaded on first run.

## ⚙️ Configuration

1. **Set up Twilio credentials** in `sms_version.py`:

   ```python
   account_sid = 'your_twilio_account_sid'
   auth_token = 'your_twilio_auth_token'
   twilio_from = '+1234567890'  # Your Twilio phone number
   twilio_to = '+0987654321'    # Recipient phone number
   ```

2. **Adjust detection interval** (optional):

   ```python
   DETECTION_INTERVAL_SECONDS = 10  # Check every 10 seconds
   ```

## 🚀 Usage

1. **Run the monitoring system**:

   ```bash
   python sms_version.py
   ```

2. **Monitor the console output**:
   - ✅ Person detected messages
   - 🚨 Empty classroom alerts
   - 📩 SMS sent confirmations
   - ❌ Error messages if any

3. **Stop the system**:
   - Press `Ctrl+C` to gracefully stop the monitoring

## 📋 How It Works

```text
START → Load Model → Setup SMS → Find Camera → Capture Frame → 
Detect Person → Person Found? → NO → Send Alert → Wait → Repeat
                              ↓ YES
                           Log Detection → Wait → Repeat
```

1. **Initialization**: Loads YOLOv8 model and configures Twilio SMS
2. **Camera Detection**: Automatically finds available camera (tests indices 0-4)
3. **Frame Capture**: Takes snapshot every 10 seconds
4. **Person Detection**: Uses YOLO to detect people (confidence > 50%)
5. **Decision Making**:
   - Person found → Log and continue
   - No person → Send SMS alert
6. **Repeat**: Continuous monitoring loop

## 📁 Project Structure

```text
CIM/
├── sms_version.py          # Main application
├── person_detection.py     # Alternative version (if present)
├── yolov8n.pt             # YOLOv8 model weights
├── yolovenv/              # Virtual environment
├── README.md              # This file
└── requirements.txt       # Dependencies (if present)
```

## 🔧 Troubleshooting

### Camera Issues

- **No camera found**: Ensure camera is connected and not used by other applications
- **Failed to read frame**: Check camera permissions and drivers

### SMS Issues

- **SMS failed**: Verify Twilio credentials and account balance
- **Invalid phone numbers**: Ensure phone numbers include country codes

### Model Issues

- **Model loading error**: Ensure `yolov8n.pt` is in the project directory
- **Detection not working**: Adjust confidence threshold in `detect_person_in_frame()`

## 📝 Customization

### Modify Detection Sensitivity

```python
# In detect_person_in_frame() function
results = model.predict(frame, conf=0.3, verbose=False)  # Lower = more sensitive
```

### Change Alert Message

```python
# In check_classroom_status() function
send_sms("Your custom alert message here")
```

### Add Multiple Recipients

```python
recipients = ['+1234567890', '+0987654321']
for number in recipients:
    # Send SMS to each recipient
```

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/new-feature`)
3. Commit changes (`git commit -am 'Add new feature'`)
4. Push to branch (`git push origin feature/new-feature`)
5. Create Pull Request

## 📄 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 🙏 Acknowledgments

- [Ultralytics YOLOv8](https://github.com/ultralytics/ultralytics) for object detection
- [Twilio](https://www.twilio.com/) for SMS notifications
- [OpenCV](https://opencv.org/) for computer vision capabilities

## 📞 Support

For issues and questions:

1. Check the troubleshooting section above
2. Open an issue on GitHub
3. Contact the development team

---
**Note**: Remember to keep your Twilio credentials secure and never commit them to public repositories.
