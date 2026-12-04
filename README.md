# AI-Assisted HSRP Recognition & Smart Campus Parking

An Edge-AI and IoT smart parking prototype designed to identify vehicle number plates, check authorization, monitor parking occupancy, and support controlled campus entry.

## Live Demo

**[Open the Smart Campus Parking Demo](https://hsrp-smart-parking-demo.onrender.com/)**

> The public website runs in demo mode with simulated sample vehicles, parking-slot readings, and events. It is not connected to a real campus, camera, Raspberry Pi, sensors, database, or physical gate.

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

## Public Web Demo (Simulated)

You can deploy a browser-based, read-only demonstration without a Raspberry Pi, camera, or sensors. The demo uses clearly labeled sample vehicle records and simulated parking-slot readings.

[![Deploy to Render](https://render.com/images/deploy-to-render-button.svg)](https://render.com/deploy?repo=https://github.com/shreyaa-hash/hsrp-smart-campus-parking)

**Live URL:** https://hsrp-smart-parking-demo.onrender.com/  
**Demo entry point:** `demo_app.py`  
**Deployment configuration:** `render.yaml`

To run the demo locally:

```bash
pip install -r requirements.txt
python demo_app.py
```

Then open `http://127.0.0.1:10000` in your browser.

**Important:** This public demo is for demonstration purposes only. It does not connect to real campus records, cameras, Raspberry Pi hardware, or physical gate controls.

---
Developed by **Shreya Gupta** · [GitHub](https://github.com/shreyaa-hash)
