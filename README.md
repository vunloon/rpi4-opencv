# Raspberry Pi 4 YOLO Object Detection System

A comprehensive Python-based real-time object detection system for Raspberry Pi 4 with USB webcam support. Detects objects, humans, behaviors, and emotions using YOLO and MediaPipe.

## Features

✅ **Real-time Object Detection** using YOLO (YOLOv8)
✅ **Human Detection & Presence** tracking
✅ **Pose Detection** for behavior analysis (standing, sitting, etc.)
✅ **Face Detection** and emotion recognition
✅ **Live Video Stream** with bounding boxes
✅ **Text Descriptions** of scene analysis
✅ **Performance Optimized** for Raspberry Pi 4
✅ **Configurable** settings for customization
✅ **Multiple Script Variants** for different use cases

## Quick Start

### 1. Prerequisites

```bash
# Update system
sudo apt-get update && sudo apt-get upgrade -y

# Install dependencies
sudo apt-get install -y python3-pip python3-dev

# System libraries for OpenCV
sudo apt-get install -y libatlas-base-dev libjasper-dev libtiff-dev
sudo apt-get install -y libhdf5-dev libharfbuzz0b libwebp6
```

### 2. Installation

```bash
# Navigate to project directory
cd /home/vunloon/dev/vscode/rpi4-opencv1

# Create virtual environment (optional but recommended)
python3 -m venv venv
source venv/bin/activate

# Install Python dependencies
pip install -r requirements.txt
```

### 3. Test Your Setup

```bash
    python3 test_camera.py
```

This will test:
- Camera connectivity
- OpenCV installation
- YOLO model
- MediaPipe
- System resources

### 4. Run Detection

Choose one of three scripts:

```bash
# Full featured version (more features, slower)
python3 detect_with_emotions.py

# Lightweight version (faster, optimized for RPi)
python3 detect_lightweight.py

# Configuration-based version (customizable via config.py)
python3 detect_with_config.py
```

## Script Comparison

| Feature | Full | Lightweight | Config |
|---------|------|------------|--------|
| Object Detection | ✅ | ✅ | ✅ |
| Pose Detection | ✅ | ✅ | ✅ |
| Face Detection | ✅ | ⚠️ | ✅ |
| Emotion Detection | ✅ | ❌ | ✅ |
| Customizable | ⚠️ | Limited | ✅ |
| Performance | Moderate | Best | Configurable |
| Recommended For | Development | Production | Custom |

## File Structure

```
rpi4-opencv1/
├── detect_with_emotions.py      # Full-featured detection script
├── detect_lightweight.py         # Lightweight optimized version
├── detect_with_config.py        # Configuration-based version
├── config.py                     # Configuration file (modify this!)
├── test_camera.py               # System testing utility
├── requirements.txt             # Python dependencies
├── SETUP_GUIDE.md              # Detailed setup instructions
└── README.md                    # This file
```

## Keyboard Controls

When running any detection script:

| Key | Action |
|-----|--------|
| `q` | Quit application |
| `s` | Save current frame as JPEG |
| `p` | Print statistics |
| `h` | Show help (config version) |

## Configuration

Edit `config.py` to customize:

```python
# Camera settings
FRAME_WIDTH = 320          # Lower = faster
FRAME_HEIGHT = 240
CAMERA_FPS = 15           # Lower = more CPU time per frame

# Model settings
YOLO_MODEL = 'yolov8n.pt' # Nano is fastest
DETECTION_CONFIDENCE = 0.45

# Performance
FRAME_SKIP = 2            # Skip frames for speed
POSE_MODEL_COMPLEXITY = 0 # 0 = lightweight

# Display
SHOW_FPS = True
SHOW_CONFIDENCE = True
```

## Performance Tips

### For Raspberry Pi 4 (4GB RAM):

1. **Use 320x240 resolution** - Fastest
2. **Set frame skip to 2** - Process every 2nd frame
3. **Use lightweight model** - yolov8n.pt
4. **Lower FPS to 15** - More processing time per frame
5. **Close other applications** - Free up memory

### Expected Performance:

- **320x240 @ 15FPS**: 5-10 FPS processing
- **416x312 @ 15FPS**: 3-5 FPS processing
- **640x480 @ 30FPS**: 1-3 FPS processing

## Output Description

The system outputs natural language descriptions like:

```
[14:32:45] Humans: 1 (standing) | Objects: cup, chair, monitor
[14:32:46] Humans: 2 (standing, sitting) | Objects: laptop
[14:32:47] No humans detected | Objects: book
```

## Troubleshooting

### Camera Not Detected

```bash
# Check connected cameras
ls /dev/video*

# Test with fswebcam
sudo apt-get install fswebcam
fswebcam test.jpg
```

### Out of Memory

```bash
# Increase swap space
sudo nano /etc/dphys-swapfile
# Change CONF_SWAPSIZE from 100 to 2048
sudo dphys-swapfile swapon
```

### Slow Performance

1. Reduce resolution in config.py
2. Increase FRAME_SKIP value
3. Use yolov8n.pt model
4. Lower CAMERA_FPS value
5. Close other applications

### Import Errors

```bash
# Reinstall dependencies
pip install --force-reinstall -r requirements.txt

# Check specific libraries
python3 -c "import cv2; import ultralytics; import mediapipe; print('OK')"
```

## Advanced Usage

### Save Video Output

```python
# In the script, add video writer:
fourcc = cv2.VideoWriter_fourcc(*'mp4v')
out = cv2.VideoWriter('output.mp4', fourcc, 15, (320, 240))
out.write(annotated_frame)
```

### Custom Object Tracking

```python
# In process_frame, add custom logic:
if class_name == 'person':
    # Your custom code here
    pass
```

### Send Data to Server

```python
import requests
requests.post('http://your-server/api/detections', json=detection_info)
```

## Model Information

### YOLO Models Available

| Model | Size | Speed | Accuracy | RAM |
|-------|------|-------|----------|-----|
| yolov8n | 3.2MB | Fastest | ⭐⭐⭐ | 300MB |
| yolov8s | 22MB | Fast | ⭐⭐⭐⭐ | 500MB |
| yolov8m | 50MB | Medium | ⭐⭐⭐⭐⭐ | 1GB |

**Recommendation**: Use `yolov8n.pt` for Raspberry Pi 4

### MediaPipe Models

- **Pose Detection**: 33 body landmarks for behavior analysis
- **Face Detection**: Detection and basic face landmarks
- **Complexity Levels**: 0 (lightweight), 1 (standard)

## System Requirements

**Minimum:**
- Raspberry Pi 4 (2GB RAM)
- 32GB SD card
- USB Webcam
- 3A power supply

**Recommended:**
- Raspberry Pi 4 (4GB+ RAM)
- 64GB SD card
- USB 3.0 Webcam
- 5A power supply

## Common Issues & Solutions

| Issue | Solution |
|-------|----------|
| Very low FPS | Reduce resolution, increase frame_skip |
| Out of memory | Increase swap, close apps, use lightweight |
| Camera freeze | Check USB connection, restart script |
| Import errors | Run `pip install -r requirements.txt` |
| No display | Use SSH with X11 forward or save to disk |

## Performance Monitoring

The scripts include built-in statistics:

```bash
# Press 'p' during execution to see:
- Total frames analyzed
- Frames with humans detected
- Average objects per frame
- Detailed object counts
```

## API Documentation

### ObjectDetectionSystem (detect_with_emotions.py)

```python
system = ObjectDetectionSystem(camera_index=0, model_name='yolov8n.pt')
system.start_time = datetime.now().timestamp()
system.run()
```

### LightweightDetectionSystem (detect_lightweight.py)

```python
system = LightweightDetectionSystem(
    camera_index=0,
    resolution=(320, 240),
    frame_skip=2
)
system.run()
```

### ConfigurableDetectionSystem (detect_with_config.py)

```python
system = ConfigurableDetectionSystem()
system.start_time = datetime.now().timestamp()
system.run()
```

## License

This project is provided as-is for educational and personal use.

## References

- [Ultralytics YOLO Documentation](https://docs.ultralytics.com/)
- [MediaPipe Solutions](https://google.github.io/mediapipe/)
- [OpenCV Documentation](https://docs.opencv.org/)
- [Raspberry Pi Official Docs](https://www.raspberrypi.com/documentation/)
- [YOLOv8 on Raspberry Pi](https://learnopencv.com/yolo11-on-raspberry-pi/)

## Support

For issues and questions:
1. Check SETUP_GUIDE.md for detailed installation help
2. Run test_camera.py to diagnose system issues
3. Review the Troubleshooting section
4. Check system resources (RAM, disk space, CPU)

## Contributing

Feel free to modify and extend these scripts for your specific use case:
- Custom object detection classes
- Integration with external services
- Additional ML models
- Hardware-specific optimizations

---

**Last Updated**: October 2024
**Compatible With**: Raspberry Pi 4, Python 3.7+
**Dependencies**: OpenCV, YOLO v8, MediaPipe, NumPy
