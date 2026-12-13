from flask import Blueprint, send_from_directory, current_app
from pathlib import Path

frontend_bp = Blueprint("frontend", __name__)
SITE_DIR = Path(__file__).resolve().parent.parent / "static" / "site"

@frontend_bp.get("/site/<path:filename>")
def site_files(filename):
    return send_from_directory(SITE_DIR, filename)
