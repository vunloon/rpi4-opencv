#!/usr/bin/env python3
"""
Camera and system testing script for Raspberry Pi setup
Run this before running the main detection script to verify everything works
"""

import cv2
import sys
import subprocess
import os
from datetime import datetime

def test_camera(camera_index=0):
    """Test if camera is accessible and working"""
    print("\n" + "="*50)
    print("TESTING CAMERA")
    print("="*50)

    cap = cv2.VideoCapture(camera_index)

    if not cap.isOpened():
        print(f"[ERROR] Cannot open camera at index {camera_index}")
        return False

    print(f"[OK] Camera {camera_index} opened successfully")

    # Try to read a frame
    ret, frame = cap.read()
    if ret:
        h, w = frame.shape[:2]
        print(f"[OK] Successfully captured frame ({w}x{h})")
    else:
        print("[ERROR] Failed to read frame from camera")
        cap.release()
        return False

    # Test different resolutions
    resolutions = [(320, 240), (416, 312), (640, 480), (1280, 960)]
    print("\nTesting different resolutions:")

    for res_w, res_h in resolutions:
        cap.set(cv2.CAP_PROP_FRAME_WIDTH, res_w)
        cap.set(cv2.CAP_PROP_FRAME_HEIGHT, res_h)

        # Get actual resolution set
        actual_w = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
        actual_h = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))

        ret, frame = cap.read()
        if ret:
            status = "OK" if (actual_w == res_w and actual_h == res_h) else "SCALED"
            print(f"  {res_w}x{res_h}: [{status}] Actual: {actual_w}x{actual_h}")
        else:
            print(f"  {res_w}x{res_h}: [FAILED]")

    cap.release()
    print("\n[OK] Camera test completed")
    return True


def test_opencv():
    """Test OpenCV installation"""
    print("\n" + "="*50)
    print("TESTING OPENCV")
    print("="*50)

    try:
        import cv2
        print(f"[OK] OpenCV version: {cv2.__version__}")

        # Test basic operations
        img = cv2.imread(__file__) or cv2.cvtColor(
            (255 * __import__('numpy').random.random((100, 100, 3))).astype('uint8'),
            cv2.COLOR_RGB2BGR
        )
        print("[OK] OpenCV basic operations working")
        return True
    except Exception as e:
        print(f"[ERROR] OpenCV test failed: {e}")
        return False


def test_ultralytics():
    """Test YOLO/Ultralytics installation"""
    print("\n" + "="*50)
    print("TESTING ULTRALYTICS YOLO")
    print("="*50)

    try:
        from ultralytics import YOLO
        print("[OK] Ultralytics imported successfully")

        # Check if model file exists or try to load it
        import os
        model_path = os.path.expanduser("~/.cache/yolov8n.pt")

        try:
            print("[INFO] Loading YOLOv8n model (this may take a minute)...")
            model = YOLO('yolov8n.pt')
            print(f"[OK] YOLOv8n model loaded")
            print(f"     Model names: {list(model.names.values())[:5]}...")
            return True
        except Exception as e:
            print(f"[WARNING] Could not load model: {e}")
            print("[INFO] Model will be downloaded when script runs")
            return True

    except Exception as e:
        print(f"[ERROR] Ultralytics test failed: {e}")
        return False


def test_mediapipe():
    """Test MediaPipe installation"""
    print("\n" + "="*50)
    print("TESTING MEDIAPIPE")
    print("="*50)

    try:
        import mediapipe as mp
        print(f"[OK] MediaPipe imported successfully")

        # Test pose detection
        print("[INFO] Testing pose detection...")
        mp_pose = mp.solutions.pose
        pose = mp_pose.Pose(
            static_image_mode=False,
            model_complexity=0,
            min_detection_confidence=0.5
        )
        print("[OK] Pose detection initialized")
        pose.close()

        # Test face detection
        print("[INFO] Testing face detection...")
        mp_face = mp.solutions.face_detection
        face = mp_face.FaceDetection()
        print("[OK] Face detection initialized")
        face.close()

        return True
    except Exception as e:
        print(f"[ERROR] MediaPipe test failed: {e}")
        return False


def test_system_resources():
    """Check system resources"""
    print("\n" + "="*50)
    print("CHECKING SYSTEM RESOURCES")
    print("="*50)

    try:
        # Check CPU
        cpu_count = os.cpu_count()
        print(f"[INFO] CPU cores: {cpu_count}")

        # Check available memory
        try:
            with open('/proc/meminfo', 'r') as f:
                for line in f:
                    if line.startswith('MemTotal'):
                        mem_total = int(line.split()[1]) // 1024 // 1024
                        print(f"[INFO] Total RAM: {mem_total} MB")
                    if line.startswith('MemAvailable'):
                        mem_avail = int(line.split()[1]) // 1024 // 1024
                        print(f"[INFO] Available RAM: {mem_avail} MB")
        except:
            print("[WARNING] Could not read memory info")

        # Check disk space
        try:
            import shutil
            total, used, free = shutil.disk_usage('/')
            free_gb = free // (1024**3)
            print(f"[INFO] Free disk space: {free_gb} GB")

            if free_gb < 1:
                print("[WARNING] Low disk space! Ensure at least 1GB for models")
        except:
            print("[WARNING] Could not read disk info")

        return True
    except Exception as e:
        print(f"[ERROR] System resource check failed: {e}")
        return False


def test_imports():
    """Test all required imports"""
    print("\n" + "="*50)
    print("TESTING ALL IMPORTS")
    print("="*50)

    imports = {
        'cv2': 'OpenCV',
        'numpy': 'NumPy',
        'mediapipe': 'MediaPipe',
        'ultralytics': 'Ultralytics',
    }

    all_ok = True
    for module, name in imports.items():
        try:
            __import__(module)
            print(f"[OK] {name} ({module})")
        except ImportError:
            print(f"[ERROR] {name} ({module}) not found")
            all_ok = False

    return all_ok


def main():
    """Run all tests"""
    print("\n")
    print("╔" + "="*48 + "╗")
    print("║" + " RASPBERRY PI YOLO DETECTION - SYSTEM TEST ".center(48) + "║")
    print("╚" + "="*48 + "╝")

    results = {
        'Imports': test_imports(),
        'OpenCV': test_opencv(),
        'System Resources': test_system_resources(),
        'Camera': test_camera(0),
        'Ultralytics': test_ultralytics(),
        'MediaPipe': test_mediapipe(),
    }

    # Print summary
    print("\n" + "="*50)
    print("TEST SUMMARY")
    print("="*50)

    for test_name, result in results.items():
        status = "[PASS]" if result else "[FAIL]"
        print(f"{test_name:.<40} {status}")

    passed = sum(1 for r in results.values() if r)
    total = len(results)

    print(f"\nTotal: {passed}/{total} tests passed")

    if passed == total:
        print("\n[SUCCESS] All tests passed! You're ready to run the detection script.")
        print("\nTo run the main script:")
        print("  python3 detect_with_emotions.py    (Full features)")
        print("  python3 detect_lightweight.py       (Better performance)")
        return 0
    else:
        print("\n[WARNING] Some tests failed. Please check errors above.")
        print("\nCommon solutions:")
        print("1. Camera not found: Check USB connection and permissions")
        print("2. Import errors: Run 'pip install -r requirements.txt'")
        print("3. Memory issues: Check available RAM and close other programs")
        print("4. Model download issues: Check internet connection")
        return 1


if __name__ == "__main__":
    sys.exit(main())
