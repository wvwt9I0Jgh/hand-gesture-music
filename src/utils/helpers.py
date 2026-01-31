import cv2
import numpy as np

def calculate_distance(point1, point2):
    return np.linalg.norm(np.array(point1) - np.array(point2))

def draw_circle(frame, center, radius, color=(0, 255, 0), thickness=-1):
    cv2.circle(frame, center, radius, color, thickness)

def draw_line(frame, point1, point2, color=(255, 0, 0), thickness=2):
    cv2.line(frame, point1, point2, color, thickness)

def get_fingertip_positions(hand_landmarks):
    return [landmark for landmark in hand_landmarks if landmark is not None]