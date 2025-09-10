import os
from dotenv import load_dotenv

load_dotenv()

class Config:
    # Telegram Bot Configuration
    TELEGRAM_BOT_TOKEN = os.getenv('TELEGRAM_BOT_TOKEN')
    TELEGRAM_CHAT_ID = os.getenv('TELEGRAM_CHAT_ID')
    
    # Camera Configuration
    CAMERA_INDEX = 0  # Default webcam
    CAMERA_WIDTH = 1280
    CAMERA_HEIGHT = 720
    CAMERA_FPS = 30
    
    # Detection Configuration
    MOTION_THRESHOLD = 5000  # Minimum area for motion detection
    PERSON_CONFIDENCE = 0.5  # Minimum confidence for person detection
    ALERT_COOLDOWN = 30  # Seconds between alerts
    
    # Video Recording Configuration
    VIDEO_CODEC = 'mp4v'
    VIDEO_EXTENSION = '.mp4'
    RECORDING_DURATION = 10  # Seconds to record after detection
    
    # Storage Configuration
    STORAGE_PATH = 'recordings'
    MAX_STORAGE_DAYS = 30  # Keep recordings for 30 days
    
    # Alert Configuration
    SEND_PHOTO = True
    SEND_VIDEO = True
    VIDEO_CLIP_DURATION = 5  # Seconds for alert video clips
