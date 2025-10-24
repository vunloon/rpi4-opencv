#!/bin/bash
# Quick installation script for Raspberry Pi 4 YOLO Detection System

set -e  # Exit on error

echo "╔════════════════════════════════════════════════════════╗"
echo "║  Raspberry Pi 4 YOLO Detection - Quick Installation   ║"
echo "╚════════════════════════════════════════════════════════╝"
echo ""

# Colors for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

# Check if running on Raspberry Pi
echo "[*] Checking system..."
if [ ! -f /etc/os-release ]; then
    echo -e "${RED}[!] This script is designed for Raspberry Pi OS${NC}"
    exit 1
fi

# Update system
echo -e "${YELLOW}[1/5] Updating system packages...${NC}"
sudo apt-get update -y
sudo apt-get upgrade -y

# Install system dependencies
echo -e "${YELLOW}[2/5] Installing system dependencies...${NC}"
sudo apt-get install -y python3-pip python3-dev
sudo apt-get install -y libatlas-base-dev libjasper-dev libtiff-dev
sudo apt-get install -y libhdf5-dev libharfbuzz0b libwebp6
sudo apt-get install -y git wget curl
sudo apt-get install -y fswebcam  # For camera testing

# Increase swap space (optional)
echo -e "${YELLOW}[3/5] Configuring swap space...${NC}"
sudo dphys-swapfile swapoff
sudo sed -i 's/^CONF_SWAPSIZE=.*/CONF_SWAPSIZE=2048/' /etc/dphys-swapfile
sudo dphys-swapfile swapon

# Create Python virtual environment
echo -e "${YELLOW}[4/5] Setting up Python virtual environment...${NC}"
if [ ! -d "venv" ]; then
    python3 -m venv venv
    echo -e "${GREEN}[✓] Virtual environment created${NC}"
else
    echo -e "${GREEN}[✓] Virtual environment already exists${NC}"
fi

# Activate virtual environment
source venv/bin/activate

# Upgrade pip
pip install --upgrade pip setuptools wheel

# Install Python dependencies
echo -e "${YELLOW}[5/5] Installing Python dependencies...${NC}"
echo "[*] This may take 20-30 minutes on Raspberry Pi 4. Be patient..."
pip install -r requirements.txt

# Verify installation
echo ""
echo -e "${YELLOW}[*] Verifying installation...${NC}"
python3 -c "import cv2; import ultralytics; import mediapipe; print('[✓] All imports successful!')" 2>/dev/null || {
    echo -e "${RED}[!] Some imports failed. Please check the output above.${NC}"
    exit 1
}

echo ""
echo "╔════════════════════════════════════════════════════════╗"
echo "║          Installation Complete! ✓                     ║"
echo "╚════════════════════════════════════════════════════════╝"
echo ""
echo -e "${GREEN}Next steps:${NC}"
echo ""
echo "1. Test your camera setup:"
echo "   python3 test_camera.py"
echo ""
echo "2. Run object detection:"
echo "   python3 detect_lightweight.py    (recommended for RPi 4)"
echo "   python3 detect_with_emotions.py  (full features)"
echo "   python3 detect_with_config.py    (customizable)"
echo ""
echo "3. Customize settings (optional):"
echo "   nano config.py"
echo ""
echo "For detailed information, see:"
echo "   - README.md for overview"
echo "   - SETUP_GUIDE.md for detailed instructions"
echo ""
echo -e "${GREEN}Tips for better performance:${NC}"
echo "  • Use detect_lightweight.py for best FPS"
echo "  • Edit config.py to reduce resolution (320x240 is fastest)"
echo "  • Lower CAMERA_FPS in config.py to 10-15"
echo "  • Increase FRAME_SKIP to 3-4"
echo ""
