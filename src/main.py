import cv2
import numpy as np
from hand_detector import HandDetector
from finger_tracker import FingerTracker
from gesture_recognizer import GestureRecognizer
from sound_generator import SoundGenerator

def main():
    hand_detector = HandDetector()
    finger_tracker = FingerTracker()
    gesture_recognizer = GestureRecognizer()
    sound_generator = SoundGenerator()

    cap = cv2.VideoCapture(0)
    cap.set(cv2.CAP_PROP_FRAME_WIDTH, 640)
    cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 480)

    while True:
        ret, frame = cap.read()
        if not ret:
            break

        frame = cv2.flip(frame, 1)

        hands = hand_detector.detect_hands(frame)

        if hands:
            fingertips = finger_tracker.track_fingers(hands, frame)
            finger_tracker.draw_fingertips(frame)
            hand_detector.draw_hands(frame)

            touched_fingers = gesture_recognizer.check_thumb_touch(fingertips)
            
            current_notes = set()
            for finger_id in touched_fingers:
                note = gesture_recognizer.get_note_for_finger(finger_id)
                if note:
                    sound_generator.play_note(note)
                    current_notes.add(note)
                    cv2.putText(frame, f"{note}!", (50, 100), cv2.FONT_HERSHEY_SIMPLEX, 2, (0, 255, 0), 3)
            
            if not touched_fingers:
                sound_generator.reset_playing()
        else:
            sound_generator.reset_playing()

        cv2.putText(frame, "Parmak uclarini bas parmaga degdir!", (10, 30), 
                   cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 255, 255), 2)
        cv2.putText(frame, "Cikis icin 'q' tusuna bas", (10, 60), 
                   cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 255, 255), 2)

        cv2.imshow("Hand Gesture Music", frame)

        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    cap.release()
    cv2.destroyAllWindows()

if __name__ == "__main__":
    main()