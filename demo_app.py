"""Public, read-only Smart Parking demo using simulated sample data."""
from datetime import datetime, timedelta
from flask import Flask, jsonify, render_template, request, Response
import csv
import io

app = Flask(__name__)

SAMPLE_VEHICLES = [
    {"plate": "UP16AB1024", "owner_name": "Aarav Sharma", "department": "CSE", "vehicle_type": "Car", "status": "approved", "created_at": "2026-11-20"},
    {"plate": "UP16CD2048", "owner_name": "Meera Singh", "department": "CSE-IoT", "vehicle_type": "Motorcycle", "status": "approved", "created_at": "2026-11-21"},
    {"plate": "UP16EF3096", "owner_name": "Kabir Verma", "department": "ECE", "vehicle_type": "Scooter", "status": "approved", "created_at": "2026-11-22"},
    {"plate": "UP16GH4012", "owner_name": "Ananya Gupta", "department": "IT", "vehicle_type": "Car", "status": "pending", "created_at": "2026-11-23"},
    {"plate": "UP16JK5120", "owner_name": "Rohan Das", "department": "ME", "vehicle_type": "Motorcycle", "status": "rejected", "created_at": "2026-11-24"},
]

def demo_state():
    now = datetime.now().astimezone()
    phase = int(now.timestamp() // 45) % 4
    occupied = [phase in (1, 2), phase in (2, 3)]
    slots = []
    for idx, is_occupied in enumerate(occupied, start=1):
        slots.append({
            "slot_id": idx, "occupied": int(is_occupied),
            "distance_cm": round(8.5 if is_occupied else 72.4 + idx * 3.1, 1),
            "sensor_status": "ok", "updated_at": (now - timedelta(seconds=4 + idx)).isoformat(timespec="seconds")
        })
    sample = [
        ("UP16AB1024", "Aarav Sharma", "entry", "approved", "Demo vehicle entry approved"),
        ("UP16CD2048", "Meera Singh", "slot", "occupied", "Slot 01 changed to occupied"),
        ("UP16EF3096", "Kabir Verma", "exit", "approved", "Demo vehicle exit recorded"),
        ("UP16GH4012", "Ananya Gupta", "entry", "pending", "Vehicle requires approval"),
        ("UP16AB1024", "Aarav Sharma", "slot", "available", "Slot 02 is now available"),
        ("UP16CD2048", "Meera Singh", "entry", "approved", "Demo vehicle entry approved"),
        ("", "", "system", "info", "Demo monitoring service started"),
    ]
    events = []
    for i, item in enumerate(sample):
        plate, owner, direction, result, note = item
        events.append({
            "event_id": len(sample) - i, "plate": plate, "owner_name": owner,
            "direction": direction, "event_time": (now - timedelta(minutes=i * 7 + 1)).isoformat(timespec="seconds"),
            "result": result, "note": note, "slot_id": 1 if direction == "slot" else None, "image_filename": ""
        })
    return now, slots, events

@app.route("/")
@app.route("/dashboard")
def dashboard():
    _, slots, _ = demo_state()
    return render_template("dashboard.html", demo_mode=True,
        counts={"total": len(SAMPLE_VEHICLES)},
        parking={"total_slots": 2, "occupied_slots": sum(s["occupied"] for s in slots)},
        vehicles=SAMPLE_VEHICLES)

@app.route("/api/dashboard-data")
def dashboard_data():
    now, slots, events = demo_state()
    occupied = sum(s["occupied"] for s in slots)
    return jsonify({
        "parking": {"total_slots": 2, "occupied_slots": occupied, "available_slots": 2 - occupied},
        "slots": slots, "today_entries": 12, "today_exits": 8,
        "latest_vehicle": next((e for e in events if e["direction"] in ("entry", "exit")), None),
        "events": events[:5], "server_time": now.isoformat(timespec="seconds")
    })

@app.route("/api/events")
def api_events():
    _, _, events = demo_state()
    plate = request.args.get("plate", "").upper().replace("-", "").replace(" ", "")
    direction = request.args.get("direction", "")
    start, end = request.args.get("start", ""), request.args.get("end", "")
    if plate:
        events = [e for e in events if plate in e["plate"].replace("-", "").replace(" ", "")]
    if direction:
        events = [e for e in events if e["direction"] == direction]
    if start:
        events = [e for e in events if e["event_time"][:10] >= start]
    if end:
        events = [e for e in events if e["event_time"][:10] <= end]
    try:
        limit = max(1, min(100, int(request.args.get("limit", 30))))
    except ValueError:
        limit = 30
    return jsonify(events[:limit])

@app.route("/api/parking-events.csv")
def download_csv():
    _, _, events = demo_state()
    output = io.StringIO()
    writer = csv.writer(output)
    writer.writerow(["Event ID", "Plate", "Owner", "Direction", "Timestamp", "Result", "Note", "Slot"])
    for e in events:
        writer.writerow([e["event_id"], e["plate"], e["owner_name"], e["direction"], e["event_time"], e["result"], e["note"], e["slot_id"] or ""])
    return Response("\ufeff" + output.getvalue(), mimetype="text/csv; charset=utf-8",
        headers={"Content-Disposition": "attachment; filename=smart_parking_demo_logs.csv"})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=10000)
