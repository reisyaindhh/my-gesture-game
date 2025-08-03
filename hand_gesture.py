# hand_gesture.py
import cv2
import mediapipe as mp

class HandDetector:
    def __init__(self):
        self.hands = mp.solutions.hands.Hands(static_image_mode=False,
                                              max_num_hands=1,
                                              min_detection_confidence=0.7)
        self.mp_draw = mp.solutions.drawing_utils

    def detect_gesture(self, frame):
        frame_rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        result = self.hands.process(frame_rgb)
        gesture = "None"

        if result.multi_hand_landmarks:
            for hand_landmarks in result.multi_hand_landmarks:
                # Titik ujung jari telunjuk dan jempol (bisa disesuaikan)
                finger_tip = hand_landmarks.landmark[8]
                thumb_tip = hand_landmarks.landmark[4]
                
                distance = abs(finger_tip.x - thumb_tip.x)
                gesture = "Open" if distance > 0.1 else "Fist"

                self.mp_draw.draw_landmarks(frame, hand_landmarks, mp.solutions.hands.HAND_CONNECTIONS)
        return frame, gesture

























# # hand_gesture.py
# import cv2
# import mediapipe as mp

# class HandGestureDetector:
#     def __init__(self):
#         self.mpHands = mp.solutions.hands
#         self.hands = self.mpHands.Hands(max_num_hands=1)
#         self.mpDraw = mp.solutions.drawing_utils

#     def get_gesture(self, frame):
#         frameRGB = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
#         result = self.hands.process(frameRGB)

#         if result.multi_hand_landmarks:
#             for handLms in result.multi_hand_landmarks:
#                 landmarks = handLms.landmark

#                 finger_tips = [8, 12, 16, 20]
#                 finger_fold_status = []

#                 for tip in finger_tips:
#                     if landmarks[tip].y < landmarks[tip - 2].y:
#                         finger_fold_status.append(True)
#                     else:
#                         finger_fold_status.append(False)

#                 if all(finger_fold_status):
#                     return "fist"  # mengepal
#                 else:
#                     return "open"  # tangan terbuka
#         return None

