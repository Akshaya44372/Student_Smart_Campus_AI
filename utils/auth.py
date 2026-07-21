import hashlib
import streamlit as st
from utils.database import load_json, save_json
from utils.helpers import log_activity

SALT = "SmartCampusAI_2026_Salt_Key"

def hash_password(password: str) -> str:
    """Hash a plain text password using SHA-256 with salt."""
    try:
        salted = f"{password}{SALT}".encode("utf-8")
        return hashlib.sha256(salted).hexdigest()
    except Exception as e:
        return ""

def verify_password(password: str, hashed: str) -> bool:
    """Verify password against hashed hash."""
    return hash_password(password) == hashed

def authenticate_user(username: str, password: str):
    """Authenticate username and password against users.json."""
    try:
        users = load_json("users")
        target_username = username.strip().lower()
        hashed_pwd = hash_password(password.strip())

        for user in users:
            if user.get("username", "").lower() == target_username:
                if user.get("password") == hashed_pwd:
                    return user
        return None
    except Exception:
        return None

def register_user(full_name: str, username: str, email: str, phone: str, password: str, role: str) -> tuple[bool, str]:
    """Register a new user in users.json."""
    try:
        users = load_json("users")
        username_clean = username.strip().lower()
        email_clean = email.strip().lower()

        # Check existing username or email
        for user in users:
            if user.get("username", "").lower() == username_clean:
                return False, "Username is already registered."
            if user.get("email", "").lower() == email_clean:
                return False, "Email address is already registered."

        new_user = {
            "id": f"USR-{len(users) + 101}",
            "full_name": full_name.strip(),
            "username": username.strip(),
            "email": email.strip(),
            "phone": phone.strip(),
            "password": hash_password(password.strip()),
            "role": role,
            "created_at": st.session_state.get("current_datetime_str", "")
        }

        users.append(new_user)
        if save_json("users", users):
            log_activity(username.strip(), "User Registered", f"New user registered with role {role}")
            return True, "Registration successful! You can now log in."
        else:
            return False, "Failed to save user data. Please try again."
    except Exception as e:
        return False, f"Registration error: {str(e)}"

def init_session_state():
    """Initialize Streamlit session state parameters."""
    if "logged_in" not in st.session_state:
        st.session_state["logged_in"] = False
    if "user" not in st.session_state:
        st.session_state["user"] = None
    if "username" not in st.session_state:
        st.session_state["username"] = None
    if "role" not in st.session_state:
        st.session_state["role"] = None
    if "theme" not in st.session_state:
        st.session_state["theme"] = "dark"
    if "current_page" not in st.session_state:
        st.session_state["current_page"] = "Login"

def login_user(user_data: dict):
    """Store user info in session state upon successful login."""
    st.session_state["logged_in"] = True
    st.session_state["user"] = user_data
    st.session_state["username"] = user_data.get("username")
    st.session_state["role"] = user_data.get("role", "Staff")
    st.session_state["current_page"] = "Dashboard"
    log_activity(user_data.get("username"), "User Login", f"User logged in as {user_data.get('role')}")

def logout_user():
    """Clear user session state and record logout event."""
    current_username = st.session_state.get("username", "Unknown")
    log_activity(current_username, "User Logout", "User logged out of the system")
    
    st.session_state["logged_in"] = False
    st.session_state["user"] = None
    st.session_state["username"] = None
    st.session_state["role"] = None
    st.session_state["current_page"] = "Login"
