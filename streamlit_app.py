import streamlit as st
import cv2
import numpy as np
import mediapipe as mp
from tensorflow.keras.models import load_model

# =========================
# PAGE CONFIG
# =========================
st.set_page_config(
    page_title="Sign Language Detection",
    page_icon="🤟",
    layout="wide"
)

# =========================
# TITLE
# =========================
st.markdown(
    """
    <h1 style='text-align:center; color:#4A90E2;'>
    Real-Time Sign Language Detection
    </h1>

    <p style='text-align:center; font-size:18px;'>
    AI-Based Gesture Recognition using Deep Learning
    </p>
    """,
    unsafe_allow_html=True
)

# =========================
# SIDEBAR
# =========================
st.sidebar.title("Project Information")

st.sidebar.info(
    """
    ### Technologies Used
    - OpenCV
    - MediaPipe
    - TensorFlow / Keras
    - Streamlit
    """
)

# =========================
# LOAD MODEL
# =========================
model = load_model("sign_language_model.h5")

# =========================
# LOAD LABELS
# =========================
with open("labels.txt", "r") as f:
    labels = f.read().splitlines()

# =========================
# MEDIAPIPE SETUP
# =========================
mp_hands = mp.solutions.hands
mp_draw = mp.solutions.drawing_utils

hands = mp_hands.Hands(
    static_image_mode=False,
    max_num_hands=1,
    min_detection_confidence=0.7
)

# =========================
# UI LAYOUT
# =========================
col1, col2 = st.columns([2,1])

with col1:
    st.subheader("Live Webcam Feed")
    run = st.checkbox("Start Camera")
    frame_window = st.image([])

with col2:
    st.subheader("Prediction Output")
    prediction_box = st.empty()

# =========================
# REAL-TIME DETECTION
# =========================
if run:

    cap = cv2.VideoCapture(0)

    sequence = []
    prediction = ""

    while cap.isOpened():

        ret, frame = cap.read()

        if not ret:
            st.error("Unable to access webcam")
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

                # Last 30 frames
                sequence = sequence[-30:]

                if len(sequence) == 30:

                    input_data = np.expand_dims(
                        sequence,
                        axis=0
                    )

                    preds = model.predict(
                        input_data,
                        verbose=0
                    )[0]

                    class_id = np.argmax(preds)

                    prediction = labels[class_id]

        # =========================
        # DISPLAY PREDICTION
        # =========================
        prediction_box.success(
            f"Detected Sign: {prediction}"
        )

        # Convert frame for streamlit
        frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

        frame_window.image(frame)

    cap.release()

# =========================
# FEATURES
# =========================
st.markdown("---")

st.subheader("Project Features")

st.markdown(
    """
    ✅ Real-Time Gesture Detection  
    ✅ Deep Learning LSTM Model  
    ✅ Hand Landmark Tracking  
    ✅ AI-Based Classification  
    ✅ User-Friendly Interface  
    """
)

# =========================
# FOOTER
# =========================
st.markdown("---")

st.markdown(
    """
    <p style='text-align:center;'>
    Developed for MCA Major Project
    </p>
    """,
    unsafe_allow_html=True
)