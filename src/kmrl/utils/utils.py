import sys
import os

# Add the project root to the path for imports
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', '..')))

from kmrl.core.database import SessionLocal
from kmrl.models.database_setup import Setting

def get_settings():
    """Fetches all settings from the database and returns them as a dictionary."""
    db = SessionLocal()
    try:
        settings = db.query(Setting).all()
        return {setting.key: setting.value for setting in settings}
    finally:
        db.close()