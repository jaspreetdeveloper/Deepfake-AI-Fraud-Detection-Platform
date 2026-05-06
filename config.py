"""
config.py - Application Configuration
Deepfake & AI Fraud Detection Platform
"""
import os

BASE_DIR = os.path.abspath(os.path.dirname(__file__))

class Config:
    # Security
    SECRET_KEY = os.environ.get('SECRET_KEY', 'deepfake-detector-ultra-secret-key-2024')
    JWT_SECRET_KEY = os.environ.get('JWT_SECRET_KEY', 'jwt-deepfake-secret-2024')
    JWT_ACCESS_TOKEN_EXPIRES = 86400  # 24 hours in seconds

    # Database
    DATABASE_PATH = os.path.join(BASE_DIR, 'deepfake_db.sqlite')

    # File Upload
    UPLOAD_FOLDER = os.path.join(BASE_DIR, 'uploads')
    MAX_CONTENT_LENGTH = 50 * 1024 * 1024  # 50 MB

    # Allowed file types
    ALLOWED_IMAGE_EXTENSIONS = {'jpg', 'jpeg', 'png', 'bmp', 'webp'}
    ALLOWED_VIDEO_EXTENSIONS = {'mp4', 'avi', 'mov', 'mkv', 'webm'}
    ALLOWED_AUDIO_EXTENSIONS = {'wav', 'mp3', 'ogg', 'flac', 'm4a'}

    ALLOWED_EXTENSIONS = (
        ALLOWED_IMAGE_EXTENSIONS |
        ALLOWED_VIDEO_EXTENSIONS |
        ALLOWED_AUDIO_EXTENSIONS
    )

    # Magic bytes for file validation (first bytes)
    MAGIC_BYTES = {
        b'\xff\xd8\xff': 'image',     # JPEG
        b'\x89PNG': 'image',           # PNG
        b'\x42\x4d': 'image',          # BMP
        b'\x00\x00\x00\x18': 'video', # MP4
        b'\x00\x00\x00\x20': 'video', # MP4
        b'RIFF': 'audio',              # WAV
        b'ID3': 'audio',               # MP3
        b'\xff\xfb': 'audio',          # MP3
        b'OggS': 'audio',              # OGG
        b'\x1a\x45\xdf\xa3': 'video', # MKV/WebM
    }

    # CORS — allow all origins in development (file://, any localhost port)
    CORS_ORIGINS = '*'

    # PDF Reports
    REPORTS_FOLDER = os.path.join(BASE_DIR, 'reports')

    # ── Email / OTP Configuration ────────────────────────────────────────
    # Set these environment variables OR edit directly for your Gmail:
    #   SMTP_EMAIL=your.email@gmail.com
    #   SMTP_PASSWORD=your-app-password     (Gmail App Password, NOT your regular password)
    #
    # To get a Gmail App Password:
    #   1. Go to myaccount.google.com → Security → 2-Step Verification → App passwords
    #   2. Generate a new app password for "Mail"
    #
    # If SMTP_EMAIL is not set, OTP will be shown on screen (DEMO MODE).
    #
    # ▼▼▼ EMAIL OTP SETTINGS ▼▼▼
    # Demo Mode (OTP shown on screen) — perfect for project demos
    # To enable real email: set your Gmail + App Password below
    SMTP_EMAIL    = ''     # e.g. 'yourname@gmail.com'
    SMTP_PASSWORD = ''     # e.g. 'your-app-password'
    SMTP_HOST = 'smtp.gmail.com'
    SMTP_PORT = 587

    OTP_EXPIRY_SECONDS = 300   # 5 minutes
    OTP_LENGTH = 6             # 6-digit code

    DEBUG = True

