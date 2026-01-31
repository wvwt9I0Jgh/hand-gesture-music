import cv2
import numpy as np

class FingerTracker:
    def __init__(self):
        self.fingertip_ids = [4, 8, 12, 16, 20]
        self.fingertip_positions = {}

    def track_fingers(self, landmarks, frame):
        self.fingertip_positions = {}
        if landmarks:
            h, w, c = frame.shape
            for hand_landmarks in landmarks:
                for tip_id in self.fingertip_ids:
                    lm = hand_landmarks[tip_id]
                    cx, cy = int(lm.x * w), int(lm.y * h)
                    self.fingertip_positions[tip_id] = (cx, cy)
        return self.fingertip_positions

    def draw_fingertips(self, frame, color=(0, 255, 255)):
        for tip_id, pos in self.fingertip_positions.items():
            cv2.circle(frame, pos, 10, color, cv2.FILLED)
            note_names = {4: "Thumb", 8: "Do", 12: "Re", 16: "Mi", 20: "Sol"}
            cv2.putText(frame, note_names.get(tip_id, ""), (pos[0]-15, pos[1]-15), 
                       cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 255, 255), 2)
        return frame

    def get_fingertip_positions(self):
        return self.fingertip_positions