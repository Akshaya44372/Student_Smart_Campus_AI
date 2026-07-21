import random
import datetime
import io
import pandas as pd
from utils.database import load_json, save_json

def get_current_datetime_str() -> str:
    """Return formatted current date time string."""
    return datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")

def log_activity(user: str, activity: str, details: str = ""):
    """Record an audit log activity entry into history.json."""
    try:
        history = load_json("history")
        new_entry = {
            "id": f"ACT-{len(history) + 1001}",
            "timestamp": get_current_datetime_str(),
            "user": user if user else "System",
            "activity": activity,
            "details": details
        }
        # Keep latest activities at top or append
        history.insert(0, new_entry)
        save_json("history", history)
    except Exception as e:
        print(f"Failed to log activity: {str(e)}")

def generate_student_id() -> str:
    """Generate a unique Student ID (STU-2026-XXXX)."""
    students = load_json("students")
    existing_ids = {s.get("id") for s in students}
    year = datetime.datetime.now().year
    
    while True:
        num = random.randint(1000, 9999)
        candidate_id = f"STU-{year}-{num}"
        if candidate_id not in existing_ids:
            return candidate_id

def calculate_dashboard_metrics() -> dict:
    """Calculate key statistics for dashboard display."""
    students = load_json("students")
    announcements = load_json("announcements")
    notices = load_json("notices")

    total_students = len(students)
    male_students = sum(1 for s in students if s.get("gender", "").lower() == "male")
    female_students = sum(1 for s in students if s.get("gender", "").lower() == "female")
    active_students = sum(1 for s in students if s.get("status", "").lower() == "active")
    inactive_students = total_students - active_students

    cgpa_list = [float(s.get("cgpa", 0)) for s in students if s.get("cgpa")]
    avg_cgpa = round(sum(cgpa_list) / len(cgpa_list), 2) if cgpa_list else 0.0

    return {
        "total_students": total_students,
        "male_students": male_students,
        "female_students": female_students,
        "active_students": active_students,
        "inactive_students": inactive_students,
        "total_announcements": len(announcements),
        "total_notices": len(notices),
        "avg_cgpa": avg_cgpa
    }

def convert_to_csv(data: list) -> bytes:
    """Convert list of dicts to CSV format bytes for download."""
    if not data:
        return b""
    df = pd.DataFrame(data)
    output = io.BytesIO()
    df.to_csv(output, index=False, encoding="utf-8")
    return output.getvalue()
