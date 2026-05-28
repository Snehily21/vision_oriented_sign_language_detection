import cv2
import numpy as np
import mediapipe as mp
import os

# ===== USER INPUT =====
label = input("Enter sign label (example: HELLO): ")
samples_to_record = int(input("How many samples to record? (example: 150): "))

save_path = f"dataset/{label}"
os.makedirs(save_path, exist_ok=True)

# ===== MEDIAPIPE SETUP =====
mp_hands = mp.solutions.hands
mp_draw = mp.solutions.drawing_utils

hands = mp_hands.Hands(
    static_image_mode=False,
    max_num_hands=1,
    min_detection_confidence=0.7
)

# ===== WEBCAM =====
cap = cv2.VideoCapture(0)

sequence = []
sample_count = 0

print("\nRecording started...")
print("Press Q to stop\n")

while cap.isOpened():

    ret, frame = cap.read()
    if not ret:
        break

    image = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    results = hands.process(image)

    if results.multi_hand_landmarks:

        for hand_landmarks in results.multi_hand_landmarks:

            mp_draw.draw_landmarks(
                frame,
                hand_landmarks,
                mp_hands.HAND_CONNECTIONS
            )

            landmarks = []

            for lm in hand_landmarks.landmark:
                landmarks.extend([lm.x, lm.y, lm.z])

            sequence.append(landmarks)

            # 30 frames = 1 sample
            if len(sequence) == 30:

                filename = f"{save_path}/{sample_count}.npy"
                np.save(filename, np.array(sequence))

                print(f"Saved sample {sample_count}")

                sample_count += 1
                sequence = []

    # Display recording info
    cv2.putText(
        frame,
        f"Sign: {label}",
        (10,40),
        cv2.FONT_HERSHEY_SIMPLEX,
        1,
        (0,255,0),
        2
    )

    cv2.putText(
        frame,
        f"Samples: {sample_count}/{samples_to_record}",
        (10,80),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.8,
        (255,0,0),
        2
    )

    cv2.imshow("Dataset Recorder", frame)

    if sample_count >= samples_to_record:
        break

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()

print("\nRecording finished!")