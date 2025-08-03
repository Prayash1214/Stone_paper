import cv2
import mediapipe as mp
import pyautogui
import os
import time

cap = cv2.VideoCapture(0)
mp_hands = mp.solutions.hands
hands = mp_hands.Hands()
mp_draw = mp.solutions.drawing_utils

cv2.namedWindow("MyCamera", cv2.WINDOW_NORMAL)

ret, frame = cap.read()
frame = cv2.flip(frame, 1)
cv2.imshow("MyCamera", frame)
cv2.waitKey(1)
time.sleep(0.5)  # give it a moment

os.system('wmctrl -r "MyCamera" -b add,above')

id_12 = id_16 = id_11 = id_15 = None

while True:
    ret, frame = cap.read()
    frame = cv2.flip(frame, 1)
    frame_rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    result = hands.process(frame_rgb)
    h, w, c = frame.shape

    if result.multi_hand_landmarks:
        for handLms in result.multi_hand_landmarks:
            for id, lm in enumerate(handLms.landmark):
                cx = int(lm.x * w)
                cy = int(lm.y * h)
                if id == 12: id_12 = cy
                if id == 16: id_16 = cy
                if id == 11: id_11 = cy
                if id == 15: id_15 = cy

            if None not in [id_12, id_11, id_16, id_15]:
                if id_12 < id_11 and id_16 < id_15:
                    pyautogui.press("k")
                elif id_12 > id_11:
                    pyautogui.press("l")
                elif id_12 < id_11 and id_16 > id_15:
                    pyautogui.press("j")

            mp_draw.draw_landmarks(frame, handLms, mp_hands.HAND_CONNECTIONS)

    cv2.imshow("MyCamera", frame)
    if cv2.waitKey(1) & 0xFF == ord("q"):
        break

cap.release()
cv2.destroyAllWindows()
