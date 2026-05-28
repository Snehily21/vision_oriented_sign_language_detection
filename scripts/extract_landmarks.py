import os
import cv2
import mediapipe as mp
import numpy as np

FRAME_PATH = "../frames"
SAVE_PATH = "../landmarks"

os.makedirs(SAVE_PATH, exist_ok=True)

mp_hands = mp.solutions.hands
hands = mp_hands.Hands(static_image_mode=False)

for gesture in os.listdir(FRAME_PATH):

    gesture_path = os.path.join(FRAME_PATH, gesture)

    for video in os.listdir(gesture_path):

        video_path = os.path.join(gesture_path, video)

        frames = sorted(os.listdir(video_path))

        # sample only 30 frames
        frames = frames[:30]

        landmarks_list = []

        for frame in frames:

            img_path = os.path.join(video_path, frame)

            image = cv2.imread(img_path)

            rgb = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)

            results = hands.process(rgb)

            if results.multi_hand_landmarks:

                for hand_landmarks in results.multi_hand_landmarks:

                    landmarks = []

                    for lm in hand_landmarks.landmark:
                        landmarks.append(lm.x)
                        landmarks.append(lm.y)
                        landmarks.append(lm.z)

                    landmarks_list.append(landmarks)

        save_file = os.path.join(SAVE_PATH, f"{gesture}_{video}.npy")

        np.save(save_file, np.array(landmarks_list))