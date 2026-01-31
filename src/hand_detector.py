import cv2
import mediapipe as mp
from mediapipe.tasks import python
from mediapipe.tasks.python import vision
import numpy as np
import urllib.request
import os

class HandDetector:
    def __init__(self):
        model_path = r"C:\temp\hand_landmarker.task"
        
        if not os.path.exists(model_path):
            url = "https://storage.googleapis.com/mediapipe-models/hand_landmarker/hand_landmarker/float16/1/hand_landmarker.task"
            urllib.request.urlretrieve(url, model_path)
        
        base_options = python.BaseOptions(model_asset_path=model_path)
        options = vision.HandLandmarkerOptions(
            base_options=base_options,
            num_hands=1,
            min_hand_detection_confidence=0.5,
            min_tracking_confidence=0.5
        )
        self.detector = vision.HandLandmarker.create_from_options(options)
        self.results = None
        self.hand_landmarks_list = None

    def detect_hands(self, frame):
        rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        mp_image = mp.Image(image_format=mp.ImageFormat.SRGB, data=rgb_frame)
        self.results = self.detector.detect(mp_image)
        self.hand_landmarks_list = self.results.hand_landmarks if self.results.hand_landmarks else None
        return self.hand_landmarks_list

    def draw_hands(self, frame):
        if self.hand_landmarks_list:
            h, w, c = frame.shape
            for hand_landmarks in self.hand_landmarks_list:
                for i, landmark in enumerate(hand_landmarks):
                    cx, cy = int(landmark.x * w), int(landmark.y * h)
                    cv2.circle(frame, (cx, cy), 3, (0, 255, 0), -1)
                
                connections = [
                    (0, 1), (1, 2), (2, 3), (3, 4),
                    (0, 5), (5, 6), (6, 7), (7, 8),
                    (0, 9), (9, 10), (10, 11), (11, 12),
                    (0, 13), (13, 14), (14, 15), (15, 16),
                    (0, 17), (17, 18), (18, 19), (19, 20),
                    (5, 9), (9, 13), (13, 17)
                ]
                for start, end in connections:
                    x1, y1 = int(hand_landmarks[start].x * w), int(hand_landmarks[start].y * h)
                    x2, y2 = int(hand_landmarks[end].x * w), int(hand_landmarks[end].y * h)
                    cv2.line(frame, (x1, y1), (x2, y2), (0, 255, 0), 2)
        return frame

    def get_landmark_positions(self, frame):
        positions = []
        if self.hand_landmarks_list:
            h, w, c = frame.shape
            for hand_landmarks in self.hand_landmarks_list:
                for id, lm in enumerate(hand_landmarks):
                    cx, cy = int(lm.x * w), int(lm.y * h)
                    positions.append((id, cx, cy))
        return positions