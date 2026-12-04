# AI-Assisted HSRP Recognition & Smart Campus Parking

An Edge-AI and IoT smart parking prototype designed to identify vehicle number plates, check authorization, monitor parking occupancy, and support controlled campus entry.

## How It Works
1. A webcam captures a vehicle image.
2. A YOLO-based detector locates the registration plate.
3. OCR extracts the plate text.
4. The recognition result is checked against the configured authorization data.
5. Ultrasonic sensors monitor parking-slot occupancy.
6. The access-control workflow can operate a servo barricade for authorized entry.
7. A Flask dashboard on a separate PC displays supported readings and events.

## Key Features
- Number-plate detection and OCR.
- Local inference and hardware control on Raspberry Pi.
- Ultrasonic parking-slot monitoring.
- Servo-based entry barrier prototype.
- Flask dashboard for monitoring.
- OLED, LED, and buzzer status feedback where integrated.

## Tech Stack & Hardware
- Python
- YOLO-based computer vision
- OCR
- Flask
- Raspberry Pi
- USB webcam
- Ultrasonic sensors
- Servo motor
- OLED / LEDs / buzzer (hardware configuration dependent)

## Run Locally
This is a hardware-assisted project. Review the wiring, device configuration, and setup notes in the repository before connecting components.

For the dashboard/server code, create a Python environment and install the dependencies required by the project, then start the configured Flask application using the entry point and settings documented in the source.

## Repository Guide
- `server.py` — Flask server/dashboard integration.
- `webcam_alpr_authorize.py` — vehicle plate recognition and authorization workflow.
- `ocr/` — OCR-related resources.
- `templates/` and `static/` — dashboard interface assets.
- `START_DASHBOARD.bat` — Windows dashboard launcher.

## Live Demo
No public web demo is configured. Demonstration requires the project software and, for the complete workflow, compatible hardware.

---
Developed by **Shreya Gupta** · [GitHub](https://github.com/shreyaa-hash)
