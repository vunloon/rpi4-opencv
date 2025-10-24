# Raspberry Pi 4 YOLO Object Detection Setup Guide

## Overview
This script performs real-time object detection, human presence detection, behavior analysis, and emotion recognition on a Raspberry Pi 4 using a USB webcam.

## Hardware Requirements
- Raspberry Pi 4 (4GB RAM minimum, 8GB recommended)
- USB Webcam
- Good power supply (3A or higher)
- SD card (32GB recommended)

## Pre-Installation Steps

### 1. Update Raspberry Pi OS
```bash
sudo apt-get update
sudo apt-get upgrade -y
```

### 2. Install System Dependencies
```bash
# OpenCV dependencies
sudo apt-get install -y python3-pip python3-dev
sudo apt-get install -y libatlas-base-dev libjasper-dev libtiff-dev libjasper-dev libharfbuzz0b libwebp6
sudo apt-get install -y libhdf5-dev libharfbuzz0b libwebp6 libtiff5
sudo apt-get install -y libjasper-dev libqtgui4 libqt4-test libhdf5-100 libharfbuzz0b libwebp6

# For GPU acceleration (optional but recommended)
sudo apt-get install -y libatlas-base-dev

# Additional tools
sudo apt-get install -y git wget curl
```

### 3. Increase Swap Space (Optional but Recommended)
Large models may require more swap space:
```bash
sudo dphys-swapfile swapoff
sudo nano /etc/dphys-swapfile
# Change CONF_SWAPSIZE=100 to CONF_SWAPSIZE=2048
sudo dphys-swapfile swapon
```

## Installation Steps

### 1. Clone or Navigate to Project Directory
```bash
cd /home/vunloon/dev/vscode/rpi4-opencv1/
```

### 2. Create Virtual Environment (Recommended)
```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Upgrade pip and setuptools
```bash
pip install --upgrade pip setuptools wheel
```

### 4. Install Python Dependencies
```bash
pip install -r requirements.txt
```

**Note:** This may take 20-30 minutes on Raspberry Pi. Be patient!

### 5. Verify Installation
```bash
python3 -c "import cv2; import ultralytics; import mediapipe; print('All imports successful!')"
```

## Running the Script

### Basic Usage
```bash
python3 detect_with_emotions.py
```

### Keyboard Controls
- **q**: Quit the application
- **s**: Save current frame as JPEG
- **p**: Print statistics about detections

### Output
The script will:
1. Open a window showing the live video feed
2. Draw bounding boxes around detected objects
3. Display object labels and confidence scores
4. Show detected human poses
5. Output text descriptions of what the camera sees
6. Print detection summary every 30 frames

## Performance Optimization Tips

### 1. Use Lighter YOLO Model
For better performance on Raspberry Pi, use smaller models:
- `yolov8n.pt` (Nano - recommended, ~3.2MB)
- `yolov8s.pt` (Small - ~22MB)

Change in script: `model_name='yolov8n.pt'`

### 2. Reduce Frame Resolution
```python
self.cap.set(cv2.CAP_PROP_FRAME_WIDTH, 320)
self.cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 240)
```

### 3. Reduce Frame Rate
```python
self.cap.set(cv2.CAP_PROP_FPS, 15)  # Instead of 30
```

### 4. Skip Frames
Process every 2nd or 3rd frame for better FPS:
```python
if frame_count % 2 == 0:
    # process frame
```

### 5. Use GPU Acceleration (if available)
Some Raspberry Pi models support hardware acceleration. Enable if available:
```bash
pip install --upgrade nvidia-jetpack  # For Jetson devices
```

## Expected Performance

On Raspberry Pi 4 (4GB RAM):
- **YOLO Object Detection**: 1-3 FPS (640x480 resolution)
- **Pose Detection**: Added overhead ~0.5-1 FPS
- **Face Detection**: Added overhead ~0.5 FPS

For better performance:
- Use lower resolution (320x240)
- Reduce frame rate (15 FPS)
- Use lighter YOLO model (nano)
- Skip frames

## Troubleshooting

### 1. Camera Not Found
```bash
# List connected cameras
ls /dev/video*

# Test camera
fswebcam -r 640x480 test.jpg
```

### 2. Out of Memory Error
Increase swap space or use smaller models:
```bash
sudo dphys-swapfile swapoff
sudo nano /etc/dphys-swapfile
# Increase CONF_SWAPSIZE to 2048 or higher
```

### 3. Slow Performance
- Reduce resolution
- Lower frame rate
- Use nano model
- Close other applications

### 4. Import Errors
```bash
# Reinstall specific packages
pip install --force-reinstall ultralytics
pip install --force-reinstall mediapipe
```

### 5. OpenCV Window Not Displaying
Use SSH? Enable X11 forwarding:
```bash
ssh -X user@raspberry_pi_ip
python3 detect_with_emotions.py
```

Or modify script to run headless (save frames to disk instead).

## Advanced Features

### Custom Object Detection
Edit the script to track specific objects:
```python
if class_name in ['person', 'dog', 'cat']:
    # Custom handling
```

### Save Video Output
Add video writer:
```python
fourcc = cv2.VideoWriter_fourcc(*'mp4v')
out = cv2.VideoWriter('output.mp4', fourcc, 30, (w, h))
out.write(annotated_frame)
```

### Connect to Cloud/Server
Send detection data to a server for logging:
```python
import requests
requests.post('http://your-server/detections', json=detection_info)
```

## Testing Checklist

- [ ] USB camera is recognized
- [ ] Script runs without import errors
- [ ] Video window displays
- [ ] Objects are detected and labeled
- [ ] Humans are detected and pose drawn
- [ ] Text descriptions are printed
- [ ] Keyboard shortcuts work
- [ ] Frame rate is acceptable

## References

- [Ultralytics YOLO Docs](https://docs.ultralytics.com/)
- [MediaPipe Pose](https://google.github.io/mediapipe/solutions/pose)
- [OpenCV Docs](https://docs.opencv.org/)
- [Raspberry Pi Documentation](https://www.raspberrypi.com/documentation/)

## License

This script is provided as-is for educational and personal use.

## Support

For issues:
1. Check the Troubleshooting section
2. Verify all dependencies are installed
3. Check Raspberry Pi resources (CPU, RAM, Disk)
4. Review console output for error messages
