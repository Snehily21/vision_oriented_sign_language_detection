import cv2
import os
from tqdm import tqdm

video_folder = "../dataset/videos"
output_folder = "../frames"

os.makedirs(output_folder, exist_ok=True)

for gesture in os.listdir(video_folder):

    gesture_path = os.path.join(video_folder, gesture)

    for video in tqdm(os.listdir(gesture_path), desc=f"Processing {gesture}"):

        video_path = os.path.join(gesture_path, video)

        cap = cv2.VideoCapture(video_path)

        frame_number = 0
        video_name = video.split(".")[0]

        save_path = os.path.join(output_folder, gesture, video_name)

        os.makedirs(save_path, exist_ok=True)

        while True:

            ret, frame = cap.read()

            if not ret:
                break

            frame_file = os.path.join(save_path, f"{frame_number}.jpg")

            cv2.imwrite(frame_file, frame)

            frame_number += 1

        cap.release()

print("Frame extraction complete!")