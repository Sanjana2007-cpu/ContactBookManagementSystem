import os

# ==========================
# APPLICATION INFORMATION
# ==========================

APP_NAME = "Contact Book Management System"
APP_VERSION = "1.0"

# ==========================
# WINDOW SETTINGS
# ==========================

WINDOW_WIDTH = 1400
WINDOW_HEIGHT = 800

THEME = "flatly"

# ==========================
# PROJECT PATHS
# ==========================

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

DATABASE_FOLDER = os.path.join(BASE_DIR, "database")
DATABASE_PATH = os.path.join(DATABASE_FOLDER, "contacts.db")

ASSETS_FOLDER = os.path.join(BASE_DIR, "Assets")
IMAGES_FOLDER = os.path.join(ASSETS_FOLDER, "images")
ICONS_FOLDER = os.path.join(ASSETS_FOLDER, "icons")

EXPORT_FOLDER = os.path.join(BASE_DIR, "exports")
BACKUP_FOLDER = os.path.join(BASE_DIR, "backups")
QR_FOLDER = os.path.join(BASE_DIR, "qr_codes")
LOG_FOLDER = os.path.join(BASE_DIR, "logs")

DEFAULT_PROFILE = os.path.join(IMAGES_FOLDER, "default_profile.png")
LOGO = os.path.join(IMAGES_FOLDER, "logo.png")