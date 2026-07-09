# 🤟 Real-Time Sign Language Recognition Engine (Computer Vision & LSTM)

**Tech Stack:** `Python` | `MediaPipe` | `TensorFlow` | `Keras` | `OpenCV` | `Streamlit`

---

## 📌 Overview

This repository contains a **High-Performance Deep Learning Pipeline** designed for real-time sign language and gesture recognition. Instead of traditional raw pixel classification, this system extracts **3D hand landmark coordinates** using MediaPipe, processes temporal frame sequences, and predicts gesture classes using a trained **LSTM (Long Short-Term Memory) network**.

### 🌟 Key Capabilities
- **Custom Ingestion Engine:** Contains dedicated scripts to record and structure your own gesture coordinate datasets.
- **Temporal Sequence Modeling:** Analyzes gestures over a rolling 30-frame window to identify motion-based signs instead of just static shapes.
- **Dual Inference Targets:** Works smoothly as a local terminal/OpenCV window or through a modern, interactive Streamlit web application.

---

## 🛠️ Project Pipeline

1. **Coordinate Extraction** ──► MediaPipe tracks 21 3D hand joints ($21 \times 3 = 63$ spatial features per frame).
2. **Data Serialization** ──► Sequence arrays are packed into rolling 30-frame configurations and stored as compressed NumPy files (`.npy`).
3. **Deep Architecture** ──► Keras LSTM network evaluates the continuous time-series trajectories.
4. **Interface Serving** ──► Streamlit handles the webcam stream and outputs instantaneous classification predictions.

---

## 📂 Repository Structure

* **record_landmark_dataset.py** ──► Captures raw webcam frames, extracts 3D joints, and saves temporal blocks.
* **create_dataset.py** ──► Compiles folder-based NumPy arrays into unified tracking data vectors (`X.npy`, `y.npy`).
* **realtime_detection.py** ──► Local test deployment script featuring live OpenCV rendering feeds.
* **streamit_app.py** ──► Interactive Web application interface designed for production deployment showcases.
* **labels.txt** ──► Dynamic catalog containing all trained sign classifications.

---

## 🔬 Algorithmic Deep Dive

### 1. Spatial Vector Tracking (`record_landmark_dataset.py`)
For every target frame where a hand is present, MediaPipe maps exactly 21 landmarks. Each joint contains explicit $(X, Y, Z)$ spatial attributes. The system flattens these joints sequentially into a 63-dimensional coordinate feature matrix:

$$\text{Frame Vector} = [x_0, y_0, z_0, x_1, y_1, z_1, \dots, x_{20}, y_{20}, z_{20}]$$

### 2. LSTM Time-Series Classification (`realtime_detection.py`)
To robustly capture the behavioral mechanics of an active gesture, single-frame data is insufficient. The engine maintains a rolling queue configuration of the last **30 consecutive frames** to shape an individual data sample with dimensions of `(1, 30, 63)`. 

This temporal array passes through an internal recurrent network layer capable of tracking motion direction and shifting finger alignments to assign label distributions using a categorical Softmax function.

---

## 🚀 Getting Started

### Installation & Prerequisites
1. Clone the repository and navigate inside:
   `git clone https://github.com/Snehily21/vision_oriented_sign_language.git`
   `cd vision_oriented_sign_language`

2. Install dependencies:
   `pip install opencv-python numpy mediapipe tensorflow streamlit`

### Custom Dataset Creation
- To record a new sign category (e.g., "THANKYOU"):
  `python record_landmark_dataset.py` *(Follow the onscreen console prompts to capture samples)*
- To compile the captured records into model-ready datasets:
  `python create_dataset.py`

### Production Deployment
- To launch the **Interactive Web Application Layout**:
  `streamlit run streamlit_app.py`
- To run the **Local Baseline Console Engine**:
  `python realtime_detection.py`

---

## 🔧 Technical Stack
- **Frameworks:** Python, OpenCV, MediaPipe Hands API, TensorFlow (Keras), Streamlit Framework
- **Data Engineering:** NumPy Vectorization, Parallel Coordinate Parsing, Sequence Reshaping Mappings

---
<p align="center">Developed as a production-grade Sequence Modeling Vision System.</p>
