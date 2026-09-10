import os

from dotenv import load_dotenv

MONGODB_URI = os.getenv("MONGODB_URL")

ALLOWED_EXTENSION = ["pdf", "txt"]

MAX_FILE_SIZE_MB = 10

UPLOAD_DIR = "uploads"
