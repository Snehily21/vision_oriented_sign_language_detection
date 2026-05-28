import cv2
import numpy as np
import mediapipe as mp
from tensorflow.keras.models import load_model

# ===== Load model =====
model = load_model("sign_language_model.h5")

# ===== Load labels =====
with open("labels.txt", "r") as f:
    labels = f.read().splitlines()

# ===== Mediapipe setup =====
mp_hands = mp.solutions.hands
mp_draw = mp.solutions.drawing_utils

hands = mp_hands.Hands(
    static_image_mode=False,
    max_num_hands=1,
    min_detection_confidence=0.7
)

# ===== Webcam =====
cap = cv2.VideoCapture(0)

sequence = []
prediction = ""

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

            # last 30 frames
            sequence = sequence[-30:]

            if len(sequence) == 30:

                input_data = np.expand_dims(sequence, axis=0)

                preds = model.predict(input_data)[0]

                class_id = np.argmax(preds)

                prediction = labels[class_id]

    # ===== Show prediction =====
    cv2.putText(
        frame,
        f"Sign: {prediction}",
        (10,40),
        cv2.FONT_HERSHEY_SIMPLEX,
        1,
        (0,255,0),
        2
    )

    cv2.imshow("Sign Language Detection", frame)

    if cv2.waitKey(1) & 0xFF == ord("q"):
        break

cap.release()
cv2.destroyAllWindows()