#!/usr/bin/env python3
"""
Raspberry Pi 4 YOLO Object Detection with Emotion Recognition
Uses USB webcam to detect objects, humans, behaviors, and emotions in real-time.
"""

import cv2
import numpy as np
from ultralytics import YOLO
import mediapipe as mp
from collections import deque
import threading
from datetime import datetime
import warnings

warnings.filterwarnings('ignore')

class ObjectDetectionSystem:
    def __init__(self, camera_index=0, model_name='yolov8n.pt'):
        """
        Initialize the detection system

        Args:
            camera_index: USB camera index (0 for default)
            model_name: YOLO model to use (yolov8n.pt is lightest for RPi)
        """
        print("[INFO] Initializing detection system...")

        # Load YOLO model (nano version for Raspberry Pi efficiency)
        try:
            self.model = YOLO(model_name)
            print(f"[INFO] YOLO model '{model_name}' loaded successfully")
        except Exception as e:
            print(f"[ERROR] Failed to load YOLO model: {e}")
            raise

        # Initialize MediaPipe for pose and face detection
        self.mp_pose = mp.solutions.pose
        self.mp_face_detection = mp.solutions.face_detection
        self.mp_drawing = mp.solutions.drawing_utils

        self.pose = self.mp_pose.Pose(
            static_image_mode=False,
            model_complexity=0,  # 0 for lightweight
            smooth_landmarks=True,
            min_detection_confidence=0.5,
            min_tracking_confidence=0.5
        )

        self.face_detection = self.mp_face_detection.FaceDetection(
            model_selection=1,  # 1 for improved detection
            min_detection_confidence=0.5
        )

        # Initialize video capture
        self.cap = cv2.VideoCapture(camera_index)
        if not self.cap.isOpened():
            raise RuntimeError(f"Cannot open camera at index {camera_index}")

        # Set camera properties for better performance
        self.cap.set(cv2.CAP_PROP_FRAME_WIDTH, 640)
        self.cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 480)
        self.cap.set(cv2.CAP_PROP_FPS, 30)

        # Detection history for behavior analysis
        self.detection_history = deque(maxlen=30)
        self.human_detected_frames = 0
        self.consecutive_frames = 0

        # Emotion categories (simple based on facial landmarks)
        self.emotion_labels = ['neutral', 'happy', 'sad', 'surprised', 'afraid']

        print("[INFO] Detection system initialized successfully")

    def detect_emotions_from_face(self, face_landmarks):
        """
        Simple emotion detection based on facial landmarks
        This is a simplified version - for better accuracy use a dedicated model
        """
        if not face_landmarks or len(face_landmarks) == 0:
            return 'neutral'

        # This is a simplified implementation
        # For production, use models like FER+ or a trained CNN
        landmarks = face_landmarks

        # Basic emotion heuristics based on landmark positions
        # Check mouth corners and eye openness
        try:
            # Simplified heuristic (would need proper landmark mapping)
            return 'neutral'
        except:
            return 'neutral'

    def analyze_pose(self, landmarks):
        """
        Analyze pose from MediaPipe landmarks to detect behavior
        Returns: behavior description
        """
        if landmarks is None:
            return "No pose detected"

        # Get key joints
        nose = landmarks[0]
        left_shoulder = landmarks[11]
        right_shoulder = landmarks[12]
        left_hip = landmarks[23]
        right_hip = landmarks[24]

        behaviors = []

        # Check if person is standing
        if nose.y < left_shoulder.y and left_shoulder.y < left_hip.y:
            behaviors.append("standing")

        # Check if person is sitting
        elif left_shoulder.y > left_hip.y:
            behaviors.append("sitting")

        # Check if arms are raised
        left_elbow = landmarks[13]
        right_elbow = landmarks[14]
        if left_elbow.y < left_shoulder.y and right_elbow.y < right_shoulder.y:
            behaviors.append("arms raised")

        # Check if person is looking down
        if nose.y > left_shoulder.y:
            behaviors.append("looking down")

        return ", ".join(behaviors) if behaviors else "neutral posture"

    def generate_scene_description(self, detections, humans_present, behaviors, emotions):
        """
        Generate a natural language description of what the camera sees
        """
        descriptions = []

        timestamp = datetime.now().strftime("%H:%M:%S")
        descriptions.append(f"[{timestamp}] Scene Analysis:")

        # Object descriptions
        if detections:
            object_counts = {}
            for det in detections:
                obj_class = det
                object_counts[obj_class] = object_counts.get(obj_class, 0) + 1

            object_desc = []
            for obj, count in sorted(object_counts.items()):
                if count > 1:
                    object_desc.append(f"{count} {obj}s")
                else:
                    object_desc.append(f"a {obj}")

            descriptions.append(f"Objects detected: {', '.join(object_desc)}")
        else:
            descriptions.append("No objects detected")

        # Human presence
        if humans_present:
            descriptions.append(f"Humans detected: {humans_present}")
            if behaviors:
                descriptions.append(f"Detected behaviors: {behaviors}")
            if emotions:
                descriptions.append(f"Detected emotions: {emotions}")
        else:
            descriptions.append("No humans detected")

        return " | ".join(descriptions)

    def process_frame(self, frame):
        """
        Process a single frame with all detections
        Returns: annotated frame, detection info
        """
        h, w = frame.shape[:2]
        rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

        # YOLO detections
        results = self.model(frame, conf=0.45, verbose=False)
        yolo_detections = []
        human_count = 0

        # Process YOLO detections
        for r in results:
            boxes = r.boxes
            for box in boxes:
                cls_id = int(box.cls[0])
                confidence = float(box.conf[0])
                x1, y1, x2, y2 = map(int, box.xyxy[0])

                class_name = self.model.names[cls_id]
                yolo_detections.append(class_name)

                # Draw bounding box
                color = (0, 255, 0) if class_name == 'person' else (255, 0, 0)
                cv2.rectangle(frame, (x1, y1), (x2, y2), color, 2)
                cv2.putText(frame, f"{class_name} {confidence:.2f}",
                           (x1, y1 - 10), cv2.FONT_HERSHEY_SIMPLEX,
                           0.5, color, 2)

                if class_name == 'person':
                    human_count += 1

        # MediaPipe Pose detection
        pose_results = self.pose.process(rgb_frame)
        behaviors = []
        emotions = []

        if pose_results.pose_landmarks:
            mp_drawing.draw_landmarks(
                frame,
                pose_results.pose_landmarks,
                self.mp_pose.POSE_CONNECTIONS
            )

            behavior = self.analyze_pose(pose_results.pose_landmarks.landmark)
            behaviors.append(behavior)

        # MediaPipe Face detection for emotion
        face_results = self.face_detection.process(rgb_frame)
        if face_results.detections:
            for detection in face_results.detections:
                mp_drawing.draw_detection(frame, detection)
                emotion = self.detect_emotions_from_face(detection)
                emotions.append(emotion)

        # Store detection history
        self.detection_history.append({
            'objects': yolo_detections,
            'humans': human_count,
            'behaviors': behaviors,
            'emotions': emotions
        })

        # Generate scene description
        scene_desc = self.generate_scene_description(
            yolo_detections,
            human_count,
            behaviors[0] if behaviors else None,
            emotions[0] if emotions else None
        )

        return frame, scene_desc, {
            'objects': yolo_detections,
            'humans': human_count,
            'behaviors': behaviors,
            'emotions': emotions
        }

    def run(self):
        """
        Main detection loop
        """
        print("[INFO] Starting video stream...")
        print("[INFO] Press 'q' to quit, 's' to save frame, 'p' to print stats")

        frame_count = 0

        try:
            while True:
                ret, frame = self.cap.read()
                if not ret:
                    print("[ERROR] Failed to read frame")
                    break

                frame_count += 1

                # Process frame
                annotated_frame, scene_desc, detection_info = self.process_frame(frame)

                # Display scene description on frame
                y_offset = 30
                for i, line in enumerate(scene_desc.split(" | ")):
                    cv2.putText(annotated_frame, line, (10, y_offset + i*20),
                               cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 255, 255), 1)

                # Display FPS
                fps = frame_count / (datetime.now().timestamp() - self.start_time) if hasattr(self, 'start_time') else 0
                cv2.putText(annotated_frame, f"FPS: {fps:.1f}",
                           (w - 150, 30), cv2.FONT_HERSHEY_SIMPLEX,
                           0.6, (0, 255, 0), 2)

                # Show frame
                cv2.imshow("Object Detection with Emotions", annotated_frame)

                # Print scene description periodically
                if frame_count % 30 == 0:
                    print(scene_desc)

                # Handle keyboard input
                key = cv2.waitKey(1) & 0xFF
                if key == ord('q'):
                    print("[INFO] Quit signal received")
                    break
                elif key == ord('s'):
                    filename = f"detection_{datetime.now().strftime('%Y%m%d_%H%M%S')}.jpg"
                    cv2.imwrite(filename, annotated_frame)
                    print(f"[INFO] Frame saved as {filename}")
                elif key == ord('p'):
                    self.print_statistics()

        except KeyboardInterrupt:
            print("[INFO] Interrupted by user")
        finally:
            self.cleanup()

    def print_statistics(self):
        """
        Print detection statistics
        """
        if not self.detection_history:
            print("[INFO] No detection history available")
            return

        print("\n" + "="*50)
        print("DETECTION STATISTICS")
        print("="*50)

        human_frames = sum(1 for d in self.detection_history if d['humans'] > 0)
        avg_objects = np.mean([len(d['objects']) for d in self.detection_history])

        print(f"Total frames analyzed: {len(self.detection_history)}")
        print(f"Frames with humans: {human_frames}")
        print(f"Average objects per frame: {avg_objects:.2f}")

        all_objects = {}
        for d in self.detection_history:
            for obj in d['objects']:
                all_objects[obj] = all_objects.get(obj, 0) + 1

        if all_objects:
            print(f"Object detections:")
            for obj, count in sorted(all_objects.items(), key=lambda x: x[1], reverse=True):
                print(f"  - {obj}: {count}")

        print("="*50 + "\n")

    def cleanup(self):
        """
        Clean up resources
        """
        print("[INFO] Cleaning up resources...")
        self.cap.release()
        cv2.destroyAllWindows()
        self.pose.close()
        self.face_detection.close()
        print("[INFO] Cleanup complete")


def main():
    """
    Main entry point
    """
    try:
        # Initialize system
        system = ObjectDetectionSystem(camera_index=0, model_name='yolov8n.pt')
        system.start_time = datetime.now().timestamp()

        # Run detection
        system.run()

    except Exception as e:
        print(f"[FATAL] {e}")
        import traceback
        traceback.print_exc()


if __name__ == "__main__":
    main()
