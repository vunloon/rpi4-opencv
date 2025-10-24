#!/usr/bin/env python3
"""
Advanced detection script using configuration file
This version uses the config.py settings for easy customization
"""

import cv2
import numpy as np
from ultralytics import YOLO
import mediapipe as mp
from collections import deque
from datetime import datetime
import warnings
import sys

warnings.filterwarnings('ignore')

# Import configuration
try:
    from config import Config
    import config
except ImportError:
    print("[ERROR] config.py not found in the same directory")
    sys.exit(1)


class ConfigurableDetectionSystem:
    def __init__(self):
        """Initialize using configuration file"""
        print("[INFO] Initializing from configuration...")

        # Load settings
        camera_settings = Config.get_camera_settings()
        yolo_settings = Config.get_yolo_settings()
        pose_settings = Config.get_pose_settings()
        performance_settings = Config.get_performance_settings()

        Config.print_all()

        # Load YOLO model
        print(f"[INFO] Loading YOLO model: {yolo_settings['model']}")
        try:
            self.model = YOLO(yolo_settings['model'])
        except Exception as e:
            print(f"[ERROR] Failed to load YOLO: {e}")
            raise

        # MediaPipe initialization
        self.mp_pose = mp.solutions.pose
        self.mp_face_detection = mp.solutions.face_detection
        self.mp_drawing = mp.solutions.drawing_utils

        self.pose = self.mp_pose.Pose(
            static_image_mode=False,
            model_complexity=pose_settings['model_complexity'],
            smooth_landmarks=pose_settings['smooth_landmarks'],
            min_detection_confidence=pose_settings['confidence'],
        )

        self.face_detection = self.mp_face_detection.FaceDetection(
            model_selection=config.FACE_DETECTION_MODEL,
            min_detection_confidence=config.FACE_CONFIDENCE
        )

        # Camera setup
        print(f"[INFO] Opening camera {camera_settings['index']}...")
        self.cap = cv2.VideoCapture(camera_settings['index'])

        if not self.cap.isOpened():
            raise RuntimeError("Cannot open camera")

        self.cap.set(cv2.CAP_PROP_FRAME_WIDTH, camera_settings['width'])
        self.cap.set(cv2.CAP_PROP_FRAME_HEIGHT, camera_settings['height'])
        self.cap.set(cv2.CAP_PROP_FPS, camera_settings['fps'])

        self.frame_skip = performance_settings['frame_skip']
        self.history_size = performance_settings['history_size']
        self.stats_interval = performance_settings['stats_interval']
        self.detection_history = deque(maxlen=self.history_size)

        self.frame_count = 0
        self.detection_count = 0
        self.yolo_settings = yolo_settings

        print("[INFO] System initialized successfully")

    def should_process_frame(self):
        """Determine if frame should be processed"""
        return self.frame_count % self.frame_skip == 0

    def draw_detection(self, frame, box, class_name, confidence):
        """Draw bounding box with configurable colors"""
        x1, y1, x2, y2 = map(int, box)

        color = (config.TEXT_COLOR_PERSON if class_name == 'person'
                else config.TEXT_COLOR_OBJECT)

        cv2.rectangle(frame, (x1, y1), (x2, y2), color, 2)

        if config.SHOW_CONFIDENCE:
            label = f"{class_name} {confidence:.2f}"
        else:
            label = class_name

        cv2.putText(frame, label, (x1, y1 - 10),
                   cv2.FONT_HERSHEY_SIMPLEX, 0.5, color, 2)

    def analyze_pose(self, landmarks):
        """Analyze pose from landmarks"""
        if not landmarks:
            return "unknown"

        nose = landmarks[0]
        left_shoulder = landmarks[11]
        right_shoulder = landmarks[12]
        left_hip = landmarks[23]

        if nose.y < left_shoulder.y and left_shoulder.y < left_hip.y:
            return "standing"
        elif left_shoulder.y > left_hip.y:
            return "sitting"
        else:
            return "other"

    def process_frame(self, frame):
        """Process a single frame"""
        h, w = frame.shape[:2]
        rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

        # YOLO detections
        detections = []
        human_count = 0

        if self.should_process_frame():
            results = self.model(frame, conf=self.yolo_settings['confidence'], verbose=False)

            for r in results:
                for box in r.boxes:
                    cls_id = int(box.cls[0])
                    confidence = float(box.conf[0])
                    class_name = self.model.names[cls_id]

                    detections.append(class_name)
                    self.draw_detection(frame, box.xyxy[0], class_name, confidence)

                    if class_name == 'person':
                        human_count += 1

        # Pose detection
        behavior = "unknown"
        if not config.SKIP_POSE_IF_NO_HUMANS or human_count > 0:
            if self.frame_count % (self.frame_skip * 2) == 0:
                pose_results = self.pose.process(rgb_frame)
                if pose_results.pose_landmarks:
                    self.mp_drawing.draw_landmarks(
                        frame,
                        pose_results.pose_landmarks,
                        self.mp_pose.POSE_CONNECTIONS
                    )
                    behavior = self.analyze_pose(pose_results.pose_landmarks.landmark)

        # Face detection
        faces = 0
        if not config.SKIP_FACE_IF_NO_HUMANS or human_count > 0:
            if self.frame_count % (self.frame_skip * 3) == 0:
                face_results = self.face_detection.process(rgb_frame)
                if face_results.detections:
                    for detection in face_results.detections:
                        self.mp_drawing.draw_detection(frame, detection)
                        faces += 1

        # Store history
        self.detection_history.append({
            'objects': detections,
            'humans': human_count,
            'behavior': behavior,
            'faces': faces
        })

        return frame, detections, human_count, behavior, faces

    def generate_scene_description(self, detections, human_count, behavior, faces):
        """Generate scene description"""
        parts = [datetime.now().strftime("%H:%M:%S")]

        if human_count > 0:
            parts.append(f"Humans: {human_count}")
            if behavior != "unknown":
                parts.append(f"({behavior})")
            if faces > 0:
                parts.append(f"[{faces} faces]")

        # Count objects (excluding person)
        object_counts = {}
        for obj in detections:
            if obj != 'person':
                object_counts[obj] = object_counts.get(obj, 0) + 1

        if object_counts:
            obj_str = ", ".join(object_counts.keys())
            parts.append(f"Objects: {obj_str}")
        elif human_count == 0:
            parts.append("No objects detected")

        return " | ".join(parts)

    def run(self):
        """Main detection loop"""
        print("[INFO] Starting detection (Press 'q' to quit, 'h' for help)")
        print("-" * 70)

        last_print = 0

        try:
            while True:
                ret, frame = self.cap.read()
                if not ret:
                    break

                self.frame_count += 1

                # Process frame
                annotated_frame, detections, human_count, behavior, faces = self.process_frame(frame)

                # Generate description
                desc = self.generate_scene_description(detections, human_count, behavior, faces)

                # Draw description on frame
                cv2.putText(annotated_frame, desc, (10, 30),
                           cv2.FONT_HERSHEY_SIMPLEX, 0.6, config.TEXT_COLOR_INFO, 2)

                # Draw FPS if enabled
                if config.SHOW_FPS and self.frame_count > 0:
                    elapsed = (datetime.now().timestamp() - self.start_time)
                    fps = self.frame_count / elapsed if elapsed > 0 else 0
                    cv2.putText(annotated_frame, f"FPS: {fps:.1f}", (10, h - 20),
                               cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 255, 0), 2)

                # Display frame
                cv2.imshow("YOLO Detection with Config", annotated_frame)

                # Print statistics periodically
                if self.stats_interval > 0 and self.frame_count % self.stats_interval == 0:
                    print(desc)

                # Handle keyboard input
                key = cv2.waitKey(1) & 0xFF
                if key == ord('q'):
                    print("\n[INFO] Quit requested")
                    break
                elif key == ord('s'):
                    filename = f"detection_{datetime.now().strftime('%Y%m%d_%H%M%S')}.jpg"
                    cv2.imwrite(filename, annotated_frame)
                    print(f"[SAVE] {filename}")
                elif key == ord('p'):
                    self.print_statistics()
                elif key == ord('h'):
                    self.print_help()

        except KeyboardInterrupt:
            print("\n[INFO] Interrupted")
        finally:
            self.cleanup()

    def print_help(self):
        """Print keyboard shortcuts"""
        print("\n" + "="*50)
        print("KEYBOARD SHORTCUTS")
        print("="*50)
        print("q - Quit")
        print("s - Save current frame")
        print("p - Print statistics")
        print("h - Show this help")
        print("="*50 + "\n")

    def print_statistics(self):
        """Print detection statistics"""
        if not self.detection_history:
            print("[INFO] No data yet")
            return

        print("\n" + "="*50)
        print("DETECTION STATISTICS")
        print("="*50)

        human_frames = sum(1 for d in self.detection_history if d['humans'] > 0)
        avg_objects = np.mean([len(d['objects']) for d in self.detection_history])
        total_faces = sum(d['faces'] for d in self.detection_history)

        print(f"Frames analyzed: {len(self.detection_history)}")
        print(f"Frames with humans: {human_frames}")
        print(f"Average objects per frame: {avg_objects:.1f}")
        print(f"Total faces detected: {total_faces}")

        # Object summary
        all_objects = {}
        for d in self.detection_history:
            for obj in d['objects']:
                if obj != 'person':
                    all_objects[obj] = all_objects.get(obj, 0) + 1

        if all_objects:
            print("\nTop detected objects:")
            for obj, count in sorted(all_objects.items(), key=lambda x: x[1], reverse=True)[:5]:
                print(f"  {obj}: {count}")

        print("="*50 + "\n")

    def cleanup(self):
        """Clean up resources"""
        print("[INFO] Cleaning up...")
        self.cap.release()
        cv2.destroyAllWindows()
        self.pose.close()
        self.face_detection.close()
        print("[INFO] Cleanup complete")


def main():
    try:
        system = ConfigurableDetectionSystem()
        system.start_time = datetime.now().timestamp()
        system.run()
    except Exception as e:
        print(f"[ERROR] {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)


if __name__ == "__main__":
    main()
