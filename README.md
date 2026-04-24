

# 💡 Somnolence & Emotion Detection Study Lamp

![Python](https://img.shields.io/badge/Python-3.8%2B-3776AB?logo=python&logoColor=white)
![OpenCV](https://img.shields.io/badge/OpenCV-Computer_Vision-5C3EE8?logo=opencv&logoColor=white)
![Dlib](https://img.shields.io/badge/Dlib-Landmarks-008000)
![DeepFace](https://img.shields.io/badge/AI-DeepFace-FF6F00)
![Arduino](https://img.shields.io/badge/Hardware-Arduino_Uno-00979D?logo=arduino&logoColor=white)

> **A real-time computer vision system that monitors user alertness and emotional well-being using Eye Aspect Ratio (EAR) and DeepFace, integrated with Arduino hardware for physical feedback.**

---

## 📖 Overview

The **Somnolence Study Lamp** addresses the risks of fatigue and reduced productivity during long study or work sessions. By combining computer vision with hardware automation, this project creates an intelligent workspace assistant that:

* **😴 Detects Drowsiness:** Tracks eye movements and calculates the EAR to identify signs of sleepiness.
* **😠 Analyzes Emotions:** Classifies facial expressions (Happy, Sad, Angry, etc.) to monitor well-being.
* **🚨 Actively Intervenes:** Triggers a physical alarm and red-light alert via an **Arduino-controlled lamp** when dangerous fatigue levels are reached.

---

## 🧠 Key Features

| Feature | Description |
| :--- | :--- |
| **🕸️ Multi-Modal Monitoring** | Combines physiological (eye closure) and psychological (emotion) data points. |
| **👁️ EAR-Based Alertness** | Uses **Dlib 68-point landmarks** to detect micro-sleeps with high precision. |
| **🎭 DeepFace Integration** | Provides real-time sentiment analysis to track user mood and stress levels. |
| **🔌 Hardware Bridge** | Implements `PySerial` to bridge the gap between AI logic and physical hardware triggers. |
| **🛡️ Smart Thresholding** | Employs a frame-counter logic to distinguish between a natural blink and actual drowsiness. |

---

## 🏗️ System Architecture

The pipeline consists of a continuous loop from image acquisition to hardware response:

```mermaid
graph LR
    A[Webcam Feed] --> B(Facial Landmark Detection)
    B --> C{EAR Calculation}
    C -- EAR < 0.23 --> D[Drowsiness Counter]
    C -- EAR > 0.23 --> E[Reset Counter]
    D -- Count > 35 --> F[(Arduino: Signal 'D')]
    F --> G[Red LED & Buzzer ON]
    B --> H[DeepFace Emotion Check]
    H --> I[Streamlit/UI Dashboard]

```

---

## 📈 Logic & Thresholds

To achieve robust detection and minimize false positives, the system follows strict mathematical rules:

### 1. The Eye Aspect Ratio (EAR)

We calculate the ratio of vertical eye landmark distances to horizontal distances. As the eye closes, the EAR approaches zero.

$$ EAR = \frac{||p_2 - p_6|| + ||p_3 - p_5||}{2 \times ||p_1 - p_4||} $$

### 2. Detection Parameters

* **Threshold:** `EAR < 0.23` (Indicates closed eyes)
* **Persistence:** `Frames > 35` (approx. 1.5 seconds) triggers the alarm.
* **Optimization:** Emotion analysis runs every **15 frames** to reduce CPU load.

---

## 🛠️ Tech Stack

* **Language:** Python 3.8+
* **Computer Vision:** OpenCV, Dlib
* **AI Framework:** DeepFace (CNN-based)
* **Hardware:** Arduino Uno, Piezo Buzzer, LED
* **Communication:** Serial (UART)

---

## 🚀 Getting Started

### 1️⃣ Hardware Setup

1. Connect your Arduino Uno to the PC.
2. Wire an **LED** (and resistor) to **Digital Pin 13**.
3. (Optional) Wire a **Buzzer** to a Digital Pin defined in your sketch.
4. Upload the sketch located in `/arduino/sketch_oct13b` via the Arduino IDE.

### 2️⃣ Installation

```bash
# Clone the repository
git clone [https://github.com/yourusername/somnolence-lamp.git](https://github.com/yourusername/somnolence-lamp.git)

# Install dependencies
pip install opencv-python numpy deepface pyserial dlib cmake

```

### 3️⃣ Run the System

```bash
python detector.py

```

---

## 👩‍💻 Author

@Vishal8500
@Abishek7952
@keerthana777z
@PHOOBESH
