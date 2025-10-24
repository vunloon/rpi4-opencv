# Complete File Overview

## Project Structure

All files are located in: `/home/vunloon/dev/vscode/rpi4-opencv1/`

## Core Detection Scripts

### 1. **detect_with_emotions.py** (13 KB) ⭐ Full Featured
**Purpose**: Complete object detection with all features
**Features**:
- YOLOv8 object detection
- Human presence detection
- Pose analysis (behavior recognition)
- Face detection
- Emotion recognition
- Natural language scene descriptions
- Full statistics and logging

**Use When**: You want complete analysis and have enough processing power

**Performance**: 1-3 FPS @ 640x480 resolution

**Key Classes**:
- `ObjectDetectionSystem`: Main detection engine
- Methods: `process_frame()`, `analyze_pose()`, `generate_scene_description()`

---

### 2. **detect_lightweight.py** (7.9 KB) ⭐⭐ Recommended
**Purpose**: Optimized for Raspberry Pi 4 performance
**Features**:
- YOLOv8 nano model (smallest, fastest)
- Human and object detection
- Basic pose analysis
- Minimal overhead
- Frame skipping for efficiency
- Memory optimized

**Use When**: Performance is critical, want real-time results

**Performance**: 5-15 FPS @ 320x240 resolution

**Key Classes**:
- `LightweightDetectionSystem`: Optimized detection engine
- Skips non-critical computations

---

### 3. **detect_with_config.py** (12 KB) ⭐ Customizable
**Purpose**: Flexible detection with external configuration
**Features**:
- All features of full version
- Fully configurable via config.py
- Professional logging
- Statistics tracking
- Keyboard shortcuts for control
- Easy parameter tweaking

**Use When**: Want control over all parameters, running tests

**Performance**: Depends on config.py settings

**Key Classes**:
- `ConfigurableDetectionSystem`: Configuration-aware engine
- Imports settings from config.py

---

### 4. **test_camera.py** (7.6 KB) 🔍 Testing Tool
**Purpose**: Verify system setup and diagnose issues
**Tests**:
- Camera connectivity
- Python library imports (cv2, ultralytics, mediapipe)
- System resources (RAM, CPU, disk)
- YOLO model loading
- MediaPipe functionality
- Different camera resolutions

**Use When**: Before running detection scripts, troubleshooting

**Output**: Detailed test report with status of each component

**Key Functions**:
- `test_camera()`: Camera connectivity
- `test_opencv()`: OpenCV functionality
- `test_ultralytics()`: YOLO model
- `test_mediapipe()`: Pose and face detection
- `test_system_resources()`: RAM, CPU, disk space

---

## Configuration Files

### 5. **config.py** (5.2 KB) ⚙️ Configuration
**Purpose**: Central configuration for detection scripts
**Configurable Parameters**:

**Camera Settings**:
```python
CAMERA_INDEX = 0
FRAME_WIDTH = 320          # 320, 416, 640, 1280
FRAME_HEIGHT = 240         # Lower = faster
CAMERA_FPS = 15            # Lower = more processing time
```

**Model Settings**:
```python
YOLO_MODEL = 'yolov8n.pt'  # nano, small, medium
DETECTION_CONFIDENCE = 0.45
```

**Performance**:
```python
FRAME_SKIP = 2             # Process every Nth frame
POSE_MODEL_COMPLEXITY = 0  # 0 = lightweight
```

**Display Options**:
```python
SHOW_FPS = True
SHOW_CONFIDENCE = True
TEXT_COLOR_PERSON = (0, 255, 0)
```

**Used By**: `detect_with_config.py`
**Optional**: Can modify directly in other scripts

---

### 6. **requirements.txt** (457 B) 📦 Dependencies
**Purpose**: Python package dependencies
**Includes**:
```
ultralytics>=8.0.0    # YOLO v8
opencv-python>=4.8.0  # Computer vision
mediapipe>=0.10.0     # Pose and face detection
numpy>=1.24.0         # Numerical computing
```

**How to Install**:
```bash
pip install -r requirements.txt
```

---

## Documentation Files

### 7. **README.md** (8.1 KB) 📖 Main Documentation
**Sections**:
- Overview and features
- Quick start guide
- File structure
- Keyboard controls
- Configuration guide
- Performance tips
- Troubleshooting
- API documentation
- References

**Best For**: Complete understanding of the system

---

### 8. **SETUP_GUIDE.md** (5.6 KB) 🔧 Installation Guide
**Sections**:
- Hardware requirements
- Pre-installation steps
- Step-by-step installation
- Performance optimization
- Expected performance metrics
- Troubleshooting
- Advanced features

**Best For**: Detailed installation and optimization

---

### 9. **QUICKSTART.md** (7.2 KB) ⚡ Quick Reference
**Sections**:
- 5-minute setup
- What you get
- Script comparison
- Keyboard controls
- Example output
- Performance table
- Optimization tips
- Common issues
- File overview

**Best For**: Quick reference and getting started fast

---

### 10. **FILES_OVERVIEW.md** (This File) 📋
**Purpose**: Complete guide to all project files
**Includes**: Description, purpose, and usage of each file

---

## Installation Script

### 11. **quick_install.sh** (3.7 KB) 🚀 Auto-Installation
**Purpose**: Automated setup for Raspberry Pi OS
**What It Does**:
1. Updates system packages
2. Installs system dependencies
3. Configures swap space
4. Creates Python virtual environment
5. Installs Python packages

**How to Use**:
```bash
chmod +x quick_install.sh
./quick_install.sh
```

**Time Required**: 20-40 minutes on Raspberry Pi 4

---

## Quick Decision Tree

**Which script should I use?**

```
Are you just testing?
├─ YES → Use test_camera.py
└─ NO → Continue...

Do you want maximum performance?
├─ YES → Use detect_lightweight.py
└─ NO → Continue...

Do you want to customize everything?
├─ YES → Use detect_with_config.py (edit config.py)
└─ NO → Use detect_with_emotions.py (full features)
```

## File Dependencies

```
detect_with_emotions.py
  ├─ requires: opencv-python, ultralytics, mediapipe, numpy
  └─ optional: config.py (not imported)

detect_lightweight.py
  ├─ requires: opencv-python, ultralytics, mediapipe, numpy
  └─ optional: config.py (not imported)

detect_with_config.py
  ├─ requires: opencv-python, ultralytics, mediapipe, numpy
  ├─ REQUIRES: config.py (must be in same directory)
  └─ standalone: Does not depend on other scripts

test_camera.py
  ├─ requires: opencv-python, ultralytics, mediapipe, numpy
  └─ standalone: Does not depend on other files

config.py
  └─ standalone: Can be edited anytime, only read by detect_with_config.py

quick_install.sh
  └─ standalone: Can run independently
```

## Recommended Setup Order

1. **Run Installation**
   ```bash
   ./quick_install.sh
   # or manually follow SETUP_GUIDE.md
   ```

2. **Test System**
   ```bash
   python3 test_camera.py
   ```

3. **Try Lightweight Version** (Recommended for RPi 4)
   ```bash
   python3 detect_lightweight.py
   ```

4. **Optimize** (Optional)
   - Edit config.py
   - Run detect_with_config.py
   - Adjust parameters based on test results

5. **Try Full Version** (Optional, if hardware allows)
   ```bash
   python3 detect_with_emotions.py
   ```

## File Sizes Summary

| File | Size | Type | Purpose |
|------|------|------|---------|
| detect_with_emotions.py | 13 KB | Python | Full featured |
| detect_with_config.py | 12 KB | Python | Configurable |
| detect_lightweight.py | 7.9 KB | Python | Optimized |
| test_camera.py | 7.6 KB | Python | Testing |
| README.md | 8.1 KB | Markdown | Documentation |
| QUICKSTART.md | 7.2 KB | Markdown | Quick reference |
| SETUP_GUIDE.md | 5.6 KB | Markdown | Installation |
| config.py | 5.2 KB | Python | Configuration |
| quick_install.sh | 3.7 KB | Shell | Auto-install |
| requirements.txt | 457 B | Text | Dependencies |
| **Total** | **~70 KB** | - | Complete system |

## Running the Scripts

### From Command Line

```bash
# Test your setup
python3 test_camera.py

# Run lightweight version (RECOMMENDED)
python3 detect_lightweight.py

# Run full version
python3 detect_with_emotions.py

# Run with custom config
python3 detect_with_config.py
```

### From Python

```python
from detect_with_emotions import ObjectDetectionSystem

system = ObjectDetectionSystem(camera_index=0)
system.run()
```

## Keyboard Controls

Works in all detection scripts:

| Key | Function |
|-----|----------|
| `q` | Quit application |
| `s` | Save current frame as JPEG |
| `p` | Print statistics to console |
| `h` | Show help (detect_with_config.py only) |

## Output Types

### 1. Video Display
Real-time window showing:
- Live webcam feed
- Bounding boxes around detected objects
- Labels with confidence scores
- Pose skeleton (body keypoints)
- Face detection boxes
- FPS counter
- Scene description text

### 2. Console Output
Text descriptions printed every 30 frames:
```
[14:32:45] Humans: 1 (standing) | Objects: cup, chair
```

### 3. Saved Frames
JPEG images saved with 's' key:
```
detection_20241024_143245.jpg
```

### 4. Statistics
Printed with 'p' key:
```
DETECTION STATISTICS
Total frames analyzed: 120
Frames with humans: 45
Average objects per frame: 2.5
```

## System Requirements Verification

After installation, verify with:

```bash
python3 -c "import cv2, ultralytics, mediapipe, numpy; print('All libraries OK!')"
```

## Troubleshooting by File

| Problem | Check File | Solution |
|---------|-----------|----------|
| Import error | requirements.txt | Reinstall: `pip install -r requirements.txt` |
| Camera not found | test_camera.py | Run test and check output |
| Performance issues | config.py | Reduce resolution or frame_skip |
| Configuration | config.py | Edit directly, then run detect_with_config.py |
| Setup issues | SETUP_GUIDE.md | Follow detailed instructions |
| Quick help | QUICKSTART.md | Check quick reference |

---

## Summary

You have a **complete, production-ready** object detection system with:
- ✅ 3 detection scripts for different use cases
- ✅ 1 diagnostic/testing tool
- ✅ Comprehensive configuration options
- ✅ Complete documentation
- ✅ Automated installation script
- ✅ All necessary dependencies listed

**Total Lines of Code**: ~1,500+ lines
**Languages**: Python, Shell, Markdown
**Dependencies**: 4 major libraries
**Platforms**: Raspberry Pi 4, Linux, Python 3.7+

---

**Last Updated**: October 24, 2024
**Version**: 1.0
**Status**: Ready for use ✅
