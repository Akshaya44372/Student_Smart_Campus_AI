import re
from utils.database import load_json

def validate_email(email: str) -> bool:
    """Validate email syntax using regex."""
    if not email:
        return False
    pattern = r"^[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+$"
    return bool(re.match(pattern, email.strip()))

def validate_phone(phone: str) -> bool:
    """Validate phone number format (10-15 digits, optional + prefix)."""
    if not phone:
        return False
    clean_phone = phone.strip().replace(" ", "").replace("-", "")
    pattern = r"^\+?[0-9]{10,14}$"
    return bool(re.match(pattern, clean_phone))

def validate_strong_password(password: str) -> tuple[bool, str]:
    """Validate password strength."""
    if len(password) < 8:
        return False, "Password must be at least 8 characters long."
    if not re.search(r"[A-Z]", password):
        return False, "Password must contain at least one uppercase letter."
    if not re.search(r"[a-z]", password):
        return False, "Password must contain at least one lowercase letter."
    if not re.search(r"[0-9]", password):
        return False, "Password must contain at least one digit."
    if not re.search(r"[!@#$%^&*(),.?\":{}|<>]", password):
        return False, "Password must contain at least one special character."
    return True, "Strong password."

def is_unique_roll_number(roll_number: str, exclude_student_id: str = None) -> bool:
    """Check if student roll number is unique in students.json."""
    students = load_json("students")
    clean_roll = roll_number.strip().upper()
    for student in students:
        if student.get("roll_number", "").strip().upper() == clean_roll:
            if exclude_student_id and student.get("id") == exclude_student_id:
                continue
            return False
    return True
