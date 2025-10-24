"""
Configuration file for YOLO detection scripts
Modify these settings to optimize performance for your Raspberry Pi setup
"""

# ===== CAMERA SETTINGS =====
CAMERA_INDEX = 0  # 0 for default USB camera, 1 for second camera, etc.

# Video resolution options:
# - (320, 240):  Very low res, best for RPi Zero, Fastest
# - (416, 312):  Low res, good for RPi 4, Fast
# - (640, 480):  Medium res, good quality, Moderate speed
# - (1280, 960): High res, best quality, Slowest
FRAME_WIDTH = 320
FRAME_HEIGHT = 240

# Frames per second for capture
CAMERA_FPS = 15  # Lower = more CPU time per frame, faster processing

# ===== YOLO MODEL SETTINGS =====
# Available models (ordered by speed):
# - 'yolov8n.pt':  Nano (3.2MB)  - FASTEST, Recommended for RPi
# - 'yolov8s.pt':  Small (22MB)  - Good balance
# - 'yolov8m.pt':  Medium (50MB) - Better accuracy, slower
YOLO_MODEL = 'yolov8n.pt'

# Object detection confidence threshold (0.0 to 1.0)
# Higher = fewer false positives but may miss objects
DETECTION_CONFIDENCE = 0.45

# ===== PROCESSING SETTINGS =====
# Process every Nth frame (2 = process 50% of frames, faster but less responsive)
FRAME_SKIP = 2

# Maximum number of frames to keep in detection history
HISTORY_SIZE = 30

# ===== POSE DETECTION SETTINGS =====
# MediaPipe pose model complexity:
# - 0: Lightweight model (fastest, less accurate)
# - 1: Standard model (balanced)
POSE_MODEL_COMPLEXITY = 0

# Smooth pose landmarks for more stable output
POSE_SMOOTH_LANDMARKS = False  # Set to True for smoother but slower

# Pose detection confidence threshold
POSE_CONFIDENCE = 0.5

# ===== FACE DETECTION SETTINGS =====
# Face detection model:
# - 0: Short-range (better for close faces)
# - 1: Full-range (better for distant faces)
FACE_DETECTION_MODEL = 1

# Face detection confidence threshold
FACE_CONFIDENCE = 0.5

# ===== DISPLAY SETTINGS =====
# Show FPS counter
SHOW_FPS = True

# Show detection confidence scores
SHOW_CONFIDENCE = True

# Text color for overlays (BGR format)
TEXT_COLOR_PERSON = (0, 255, 0)  # Green for person
TEXT_COLOR_OBJECT = (255, 0, 0)  # Blue for objects
TEXT_COLOR_INFO = (0, 255, 255)  # Yellow for info

# ===== PERFORMANCE SETTINGS =====
# Skip pose detection if no humans detected
SKIP_POSE_IF_NO_HUMANS = True

# Skip face detection if no humans detected
SKIP_FACE_IF_NO_HUMANS = True

# Print statistics every N frames (0 to disable)
STATS_PRINT_INTERVAL = 30

# Save detection frames (set to 0 to disable)
# SAVE_INTERVAL = 300  # Save every 300 frames

# ===== ADVANCED SETTINGS =====
# Use GPU if available (requires CUDA/OPENCL)
USE_GPU = False

# Number of worker threads for pose detection
NUM_THREADS = 1

# Thread settings
NUM_POSE_THREADS = 1

# ===== REGION OF INTEREST (Optional) =====
# Define a region of interest to process (x1, y1, x2, y2)
# Set to None to use entire frame
ROI = None  # Example: (100, 100, 500, 400)

# ===== KEYBOARD SHORTCUTS =====
# q: Quit
# s: Save frame
# p: Print statistics
# f: Toggle FPS display
# d: Toggle detection details

# ===== BEHAVIOR DETECTION SETTINGS =====
# Minimum frames of presence to consider as "person present"
MIN_PRESENCE_FRAMES = 5

# Behavior labels
BEHAVIOR_LABELS = {
    'standing': 'Person is standing',
    'sitting': 'Person is sitting',
    'lying': 'Person is lying down',
    'arms_raised': 'Person has arms raised',
    'looking_down': 'Person is looking down',
    'walking': 'Person is walking',
}

# ===== EMOTION DETECTION SETTINGS (for advanced models) =====
EMOTION_LABELS = ['neutral', 'happy', 'sad', 'surprised', 'afraid', 'angry']

# ===== OUTPUT SETTINGS =====
# Log detections to file
LOG_DETECTIONS = False
LOG_FILE = 'detections.log'

# Enable debug mode
DEBUG = False

# ===== HARDAWARE ACCELERATION =====
# For Raspberry Pi with specific accelerators
# Options: None, 'neon', 'vfp', 'neon_dotprod'
HARDWARE_ACCELERATION = None


class Config:
    """Configuration class for easy access"""

    @staticmethod
    def get_camera_settings():
        return {
            'index': CAMERA_INDEX,
            'width': FRAME_WIDTH,
            'height': FRAME_HEIGHT,
            'fps': CAMERA_FPS,
        }

    @staticmethod
    def get_yolo_settings():
        return {
            'model': YOLO_MODEL,
            'confidence': DETECTION_CONFIDENCE,
        }

    @staticmethod
    def get_pose_settings():
        return {
            'model_complexity': POSE_MODEL_COMPLEXITY,
            'smooth_landmarks': POSE_SMOOTH_LANDMARKS,
            'confidence': POSE_CONFIDENCE,
        }

    @staticmethod
    def get_performance_settings():
        return {
            'frame_skip': FRAME_SKIP,
            'history_size': HISTORY_SIZE,
            'stats_interval': STATS_PRINT_INTERVAL,
        }

    @staticmethod
    def print_all():
        """Print all configuration"""
        print("=" * 50)
        print("CONFIGURATION SETTINGS")
        print("=" * 50)
        print(f"Camera: {CAMERA_INDEX} @ {FRAME_WIDTH}x{FRAME_HEIGHT} @ {CAMERA_FPS}FPS")
        print(f"YOLO Model: {YOLO_MODEL} (confidence: {DETECTION_CONFIDENCE})")
        print(f"Pose Model: Complexity {POSE_MODEL_COMPLEXITY}")
        print(f"Frame Skip: {FRAME_SKIP}")
        print(f"GPU: {'Enabled' if USE_GPU else 'Disabled'}")
        print("=" * 50)
