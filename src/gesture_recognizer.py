import cv2
import numpy as np

class GestureRecognizer:
    def __init__(self, touch_threshold=40):
        self.touch_threshold = touch_threshold
        self.finger_notes = {8: "Do", 12: "Re", 16: "Mi", 20: "Sol"}

    def check_thumb_touch(self, fingertip_positions):
        touched_fingers = []
        
        if 4 not in fingertip_positions:
            return touched_fingers
        
        thumb_pos = fingertip_positions[4]
        
        for finger_id in [8, 12, 16, 20]:
            if finger_id in fingertip_positions:
                finger_pos = fingertip_positions[finger_id]
                distance = np.linalg.norm(np.array(thumb_pos) - np.array(finger_pos))
                if distance < self.touch_threshold:
                    touched_fingers.append(finger_id)
        
        return touched_fingers

    def get_note_for_finger(self, finger_id):
        return self.finger_notes.get(finger_id, None)