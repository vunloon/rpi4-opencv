#!/usr/bin/env python3
"""
Lightweight version for better performance on Raspberry Pi 4
Optimized for speed with reduced features but still functional
"""

import cv2
import numpy as np
from ultralytics import YOLO
import mediapipe as mp
from datetime import datetime
import warnings

warnings.filterwarnings('ignore')

class LightweightDetectionSystem:
    def __init__(self, camera_index=0, resolution=(320, 240), frame_skip=2):
        """
        Lightweight initialization for Raspberry Pi

        Args:
            camera_index: USB camera index
            resolution: Tuple (width, height) for frame resolution
            frame_skip: Process every Nth frame (2 = process every 2nd frame)
        """
        print("[INFO] Initializing lightweight detection system...")

        # Load YOLO nano model (smallest and fastest)
        try:
            self.model = YOLO('yolov8n.pt')
            print("[INFO] YOLO nano model loaded")
        except Exception as e:
            print(f"[ERROR] Failed to load model: {e}")
            raise

        # Initialize MediaPipe with minimal resources
        self.mp_pose = mp.solutions.pose
        self.pose = self.mp_pose.Pose(
            static_image_mode=False,
            model_complexity=0,  # Minimum complexity
            smooth_landmarks=False,  # Disable smoothing for speed
            min_detection_confidence=0.6,
            min_tracking_confidence=0.5
        )

        # Initialize camera
        self.cap = cv2.VideoCapture(camera_index)
        if not self.cap.isOpened():
            raise RuntimeError(f"Cannot open camera at index {camera_index}")

        # Set low resolution for speed
        w, h = resolution
        self.cap.set(cv2.CAP_PROP_FRAME_WIDTH, w)
        self.cap.set(cv2.CAP_PROP_FRAME_HEIGHT, h)
        self.cap.set(cv2.CAP_PROP_FPS, 15)  # Lower FPS for better processing

        self.frame_skip = frame_skip
        self.frame_count = 0
        self.last_detections = []
        self.resolution = resolution

        print(f"[INFO] Camera initialized at {w}x{h}")

    def simple_behavior_detection(self, landmarks):
        """Simplified behavior detection"""
        if not landmarks:
            return "unknown"

        nose = landmarks[0]
        left_shoulder = landmarks[11]
        right_shoulder = landmarks[12]

        if nose.y < left_shoulder.y:
            return "standing"
        else:
            return "sitting/bending"

    def process_frame(self, frame):
        """Process frame with minimal overhead"""
        # YOLO detection
        results = self.model(frame, conf=0.40, verbose=False)
        detections = []
        human_count = 0

        # Draw detections
        h, w = frame.shape[:2]
        for r in results:
            for box in r.boxes:
                cls_id = int(box.cls[0])
                x1, y1, x2, y2 = map(int, box.xyxy[0])

                class_name = self.model.names[cls_id]
                detections.append(class_name)

                # Draw minimal bounding box
                color = (0, 255, 0) if class_name == 'person' else (255, 0, 0)
                cv2.rectangle(frame, (x1, y1), (x2, y2), color, 1)

                # Only show class name, skip confidence for speed
                cv2.putText(frame, class_name, (x1, y1 - 5),
                           cv2.FONT_HERSHEY_SIMPLEX, 0.4, color, 1)

                if class_name == 'person':
                    human_count += 1

        # Pose detection (skip most frames for speed)
        behavior = ""
        if self.frame_count % (self.frame_skip * 2) == 0 and human_count > 0:
            rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
            pose_results = self.pose.process(rgb_frame)

            if pose_results.pose_landmarks:
                # Draw minimal landmarks
                for landmark in pose_results.pose_landmarks.landmark[::4]:  # Every 4th landmark
                    x = int(landmark.x * w)
                    y = int(landmark.y * h)
                    cv2.circle(frame, (x, y), 2, (0, 255, 255), 1)

                behavior = self.simple_behavior_detection(
                    pose_results.pose_landmarks.landmark
                )

        self.last_detections = detections
        return frame, human_count, detections, behavior

    def generate_description(self, human_count, detections, behavior):
        """Generate quick scene description"""
        desc = f"[{datetime.now().strftime('%H:%M:%S')}] "

        if human_count > 0:
            desc += f"Humans: {human_count} ({behavior}) | "

        # Count objects
        object_counts = {}
        for obj in detections:
            if obj != 'person':
                object_counts[obj] = object_counts.get(obj, 0) + 1

        if object_counts:
            objs = ", ".join([f"{obj}" for obj in object_counts.keys()])
            desc += f"Objects: {objs}"
        else:
            desc += "No objects detected"

        return desc

    def run(self):
        """Main detection loop"""
        print("[INFO] Starting detection (press 'q' to quit)")

        fps_history = []

        try:
            while True:
                ret, frame = self.cap.read()
                if not ret:
                    break

                self.frame_count += 1

                # Process every Nth frame
                if self.frame_count % self.frame_skip == 0:
                    start_time = datetime.now()

                    annotated_frame, human_count, detections, behavior = self.process_frame(frame)

                    # Generate description
                    desc = self.generate_description(human_count, detections, behavior)

                    # Add text to frame
                    cv2.putText(annotated_frame, desc, (5, 20),
                               cv2.FONT_HERSHEY_SIMPLEX, 0.4, (0, 255, 255), 1)

                    # Calculate and display FPS
                    elapsed = (datetime.now() - start_time).total_seconds()
                    if elapsed > 0:
                        frame_fps = 1.0 / elapsed
                        fps_history.append(frame_fps)
                        if len(fps_history) > 10:
                            fps_history.pop(0)

                        avg_fps = sum(fps_history) / len(fps_history)
                        cv2.putText(annotated_frame, f"FPS: {avg_fps:.1f}",
                                   (5, self.resolution[1] - 10),
                                   cv2.FONT_HERSHEY_SIMPLEX, 0.4, (0, 255, 0), 1)

                    frame = annotated_frame

                # Always show frame
                cv2.imshow("Lightweight Detection", frame)

                # Print description periodically
                if self.frame_count % (self.frame_skip * 30) == 0:
                    desc = self.generate_description(human_count, detections, behavior)
                    print(desc)

                # Handle keyboard
                key = cv2.waitKey(1) & 0xFF
                if key == ord('q'):
                    break
                elif key == ord('s'):
                    filename = f"detection_{datetime.now().strftime('%Y%m%d_%H%M%S')}.jpg"
                    cv2.imwrite(filename, frame)
                    print(f"[INFO] Saved {filename}")

        except KeyboardInterrupt:
            print("[INFO] Interrupted")
        finally:
            self.cleanup()

    def cleanup(self):
        """Clean up resources"""
        print("[INFO] Cleaning up...")
        self.cap.release()
        cv2.destroyAllWindows()
        self.pose.close()


def main():
    try:
        # Lightweight settings for Raspberry Pi 4
        system = LightweightDetectionSystem(
            camera_index=0,
            resolution=(320, 240),  # Low resolution for speed
            frame_skip=2  # Process every 2nd frame
        )
        system.run()
    except Exception as e:
        print(f"[ERROR] {e}")
        import traceback
        traceback.print_exc()


if __name__ == "__main__":
    main()
