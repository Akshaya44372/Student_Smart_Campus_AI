import os
import json
import logging

logging.basicConfig(level=logging.INFO, format="%(asctime)s - %(levelname)s - %(message)s")

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DB_DIR = os.path.join(BASE_DIR, "database")

# File paths
FILES = {
    "users": os.path.join(DB_DIR, "users.json"),
    "students": os.path.join(DB_DIR, "students.json"),
    "announcements": os.path.join(DB_DIR, "announcements.json"),
    "notices": os.path.join(DB_DIR, "notices.json"),
    "history": os.path.join(DB_DIR, "history.json")
}

def ensure_database_exists():
    """Ensure database directory and required JSON files exist with valid initial JSON content."""
    try:
        if not os.path.exists(DB_DIR):
            os.makedirs(DB_DIR, exist_ok=True)
            logging.info(f"Created database directory at {DB_DIR}")

        for key, filepath in FILES.items():
            if not os.path.exists(filepath):
                with open(filepath, "w", encoding="utf-8") as f:
                    json.dump([], f, indent=4)
                logging.info(f"Initialized empty database file: {filepath}")
    except Exception as e:
        logging.error(f"Error ensuring database files exist: {str(e)}")

def load_json(db_key: str) -> list:
    """Safely load data from a specified JSON database file."""
    ensure_database_exists()
    filepath = FILES.get(db_key)
    if not filepath:
        logging.error(f"Invalid DB key: {db_key}")
        return []

    try:
        if os.path.exists(filepath):
            with open(filepath, "r", encoding="utf-8") as f:
                data = json.load(f)
                if isinstance(data, list):
                    return data
                else:
                    logging.warning(f"Corrupted format in {filepath}. Resetting to empty list.")
                    save_json(db_key, [])
                    return []
        else:
            save_json(db_key, [])
            return []
    except (json.JSONDecodeError, Exception) as e:
        logging.error(f"Error reading JSON from {filepath}: {str(e)}. Repairing file.")
        save_json(db_key, [])
        return []

def save_json(db_key: str, data: list) -> bool:
    """Safely save a list of dicts to a JSON database file."""
    ensure_database_exists()
    filepath = FILES.get(db_key)
    if not filepath:
        logging.error(f"Invalid DB key for saving: {db_key}")
        return False

    try:
        # Atomic save approach using temporary file
        temp_filepath = f"{filepath}.tmp"
        with open(temp_filepath, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=4, ensure_ascii=False)

        os.replace(temp_filepath, filepath)
        return True
    except Exception as e:
        logging.error(f"Failed to save JSON to {filepath}: {str(e)}")
        return False
