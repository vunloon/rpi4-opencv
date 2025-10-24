# Quick Start Guide

## 5-Minute Setup

### Step 1: Update System
```bash
sudo apt-get update && sudo apt-get upgrade -y
```

### Step 2: Install Dependencies
```bash
sudo apt-get install -y python3-pip python3-dev libatlas-base-dev libjasper-dev libtiff-dev
```

### Step 3: Clone and Install
```bash
cd /home/vunloon/dev/vscode/rpi4-opencv1
python3 -m venv venv
source venv/bin/activate
pip install --upgrade pip
pip install -r requirements.txt
```

### Step 4: Test
```bash
python3 test_camera.py
```

### Step 5: Run
```bash
# Best performance for Raspberry Pi 4:
python3 detect_lightweight.py

# Or with full features:
python3 detect_with_emotions.py

# Or customizable:
python3 detect_with_config.py
```

## What You Get

The complete system includes **4 Python scripts** and **configuration files**:

### Detection Scripts

1. **detect_with_emotions.py** (Full Featured)
   - ✅ Object detection (YOLO)
   - ✅ Human presence detection
   - ✅ Pose analysis (standing, sitting, etc.)
   - ✅ Face detection
   - ✅ Emotion detection
   - ✅ Natural language scene descriptions
   - ⏱️ Performance: 1-3 FPS @ 640x480

2. **detect_lightweight.py** (Optimized)
   - ✅ Object detection (YOLO)
   - ✅ Human presence detection
   - ✅ Basic pose analysis
   - ❌ Emotion detection (disabled)
   - ⏱️ Performance: 5-10 FPS @ 320x240

3. **detect_with_config.py** (Customizable)
   - ✅ All features of full version
   - ✅ Fully configurable via config.py
   - ✅ Easy to adjust for your hardware
   - ⏱️ Performance: Depends on settings

4. **test_camera.py** (Diagnostic Tool)
   - Tests camera connectivity
   - Verifies all libraries
   - Checks system resources
   - Tests different resolutions

### Configuration

**config.py** - Central configuration file
- Camera settings (resolution, FPS)
- Model selection
- Processing parameters
- Display options
- Performance tuning

## Keyboard Controls

| Key | Action |
|-----|--------|
| `q` | Quit |
| `s` | Save frame |
| `p` | Print stats |

## Example Output

```
[14:32:45] Humans: 1 (standing) | Objects: cup, chair, monitor
[14:32:46] Humans: 2 (sitting, standing) | Objects: laptop
[14:32:47] No humans detected | Objects: book
```

Video window shows:
- Live webcam feed
- Bounding boxes around objects
- Pose skeleton (body keypoints)
- Face landmarks
- Real-time FPS

## Performance on Raspberry Pi 4

| Resolution | FPS | Model | Features |
|-----------|-----|-------|----------|
| 320×240 | 10-15 | yolov8n | Lightweight |
| 416×312 | 5-8 | yolov8n | Lightweight |
| 640×480 | 2-4 | yolov8n | Lightweight |
| 640×480 | 1-2 | yolov8s | Full |

## Optimization Tips

### For Maximum Speed:
1. Edit `config.py`:
   ```python
   FRAME_WIDTH = 320
   FRAME_HEIGHT = 240
   CAMERA_FPS = 10
   FRAME_SKIP = 2
   ```
2. Run `detect_lightweight.py`

### For Best Quality:
1. Use higher resolution in config
2. Set lower FRAME_SKIP
3. Use yolov8s model
4. Run `detect_with_emotions.py`

### For Custom Needs:
1. Edit `config.py` to your requirements
2. Run `detect_with_config.py`

## Common Issues

### Camera not found?
```bash
ls /dev/video*
fswebcam test.jpg
```

### Out of memory?
```bash
# Increase swap
sudo sed -i 's/^CONF_SWAPSIZE=.*/CONF_SWAPSIZE=2048/' /etc/dphys-swapfile
sudo dphys-swapfile swapon
```

### Slow performance?
- Reduce resolution in `config.py`
- Increase `FRAME_SKIP` value
- Close other applications
- Use `detect_lightweight.py`

### Import errors?
```bash
pip install --force-reinstall -r requirements.txt
```

## What Each Script Does

### detect_with_emotions.py
**Best for**: Development, learning, complete analysis

**Features**:
- Detects all objects in frame
- Finds humans and analyzes poses
- Detects faces and emotions
- Provides detailed scene description

**Output**: Real-time video with overlays + text descriptions

---

### detect_lightweight.py
**Best for**: Production, RPi deployment, speed

**Features**:
- Detects objects
- Finds humans and basic pose
- Skips heavy computations
- Optimized for low resources

**Output**: Real-time video with minimal overhead

---

### detect_with_config.py
**Best for**: Custom deployments, experimentation

**Features**:
- All features configurable
- Central config.py file
- Easy to adjust on the fly
- Good for research

**Output**: Customizable based on config.py settings

---

### test_camera.py
**Best for**: Debugging, system verification

**Tests**:
- Camera connectivity
- Library imports
- System resources
- Model loading
- Different resolutions

**Output**: Diagnostic report

## File Overview

```
📁 rpi4-opencv1/
├── 🐍 detect_with_emotions.py    ← Full featured version
├── 🐍 detect_lightweight.py       ← Fast version
├── 🐍 detect_with_config.py      ← Configurable version
├── 🐍 test_camera.py             ← Test script
├── ⚙️  config.py                  ← Configuration file
├── 📦 requirements.txt            ← Python packages
├── 📄 README.md                   ← Full documentation
├── 📄 SETUP_GUIDE.md              ← Installation details
├── 📄 QUICKSTART.md               ← This file
└── 🔧 quick_install.sh            ← Auto installation
```

## Next Steps

1. **Test your setup**: `python3 test_camera.py`
2. **Choose your script**: Start with `detect_lightweight.py`
3. **Customize if needed**: Edit `config.py`
4. **Run detection**: `python3 detect_lightweight.py`
5. **Monitor performance**: Press 'p' for statistics
6. **Optimize**: Adjust config for better FPS

## Advanced Usage

### Save video output:
```python
# Add to script in process_frame():
fourcc = cv2.VideoWriter_fourcc(*'mp4v')
out = cv2.VideoWriter('output.mp4', fourcc, fps, (w, h))
out.write(annotated_frame)
```

### Send to remote server:
```python
import requests
requests.post('http://your-server/api/detections', json=data)
```

### Track specific objects:
```python
if class_name == 'person':
    # Your custom logic
```

## Requirements

**Hardware**:
- Raspberry Pi 4 (4GB+ RAM recommended)
- USB Webcam
- Good power supply (3A+)

**Software**:
- Python 3.7+
- See requirements.txt

## Support Files

- **README.md**: Comprehensive documentation
- **SETUP_GUIDE.md**: Detailed installation steps
- **config.py**: All configurable parameters
- **quick_install.sh**: Automated installation script

## Tips

✅ **Do**:
- Start with lightweight version
- Monitor FPS with 'p' key
- Read README.md for details
- Test camera first

❌ **Don't**:
- Use high resolution on RPi 2/3
- Run without enough swap
- Run too many models simultaneously
- Ignore error messages

## Performance Expectations

**Raspberry Pi 4 (4GB)**:
- Object Detection: ✅ Works well
- Pose Detection: ✅ Works
- Face Detection: ✅ Works
- Emotion Detection: ⚠️ Slower

**Expected FPS**:
- Lightweight: 5-15 FPS
- Full: 1-3 FPS

## Troubleshooting

| Problem | Solution |
|---------|----------|
| Low FPS | Reduce resolution, use lightweight version |
| Camera error | Check USB, run `fswebcam` test |
| Out of memory | Increase swap, close apps |
| Import error | Reinstall dependencies |
| Slow startup | Model downloading (first run only) |

## Contact & Support

See README.md and SETUP_GUIDE.md for more information.

---

**Ready to go!** 🚀

Run: `python3 detect_lightweight.py`
