# 🚨 Automated Surveillance Weapon Detection using OpenCV

[![Python](https://img.shields.io/badge/Python-3.8%2B-blue.svg)](https://www.python.org/)
[![OpenCV](https://img.shields.io/badge/OpenCV-Computer%20Vision-green.svg)](https://opencv.org/)
[![License](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

An automated, real-time computer vision surveillance system designed to detect weapons (firearms) in live video feeds. Built with **Python**, **OpenCV**, and **imutils**, this project leverages custom Haar Cascade classifiers to provide instant visual overlays and terminal alerts when a potential security threat is detected.

---

## 🌟 Key Features

- **🎥 Live Video Stream Analysis:** Captures and processes real-time camera feed using OpenCV.
- **🎯 Custom Haar Cascade Classifier:** Uses trained cascade XML filters (`cascade.xml`) tailored for object/weapon detection.
- **🚨 Instant Threat Overlay:** Highlights detected weapons with red bounding boxes and bold visual warning labels (`WEAPON DETECTED`).
- **⚡ Console Alerts:** Displays live warning notifications directly in the terminal log when threats appear in the frame.
- **⚙️ False Positive Control:** Tuned detection parameters (`minNeighbors`, `scaleFactor`, `minSize`) to minimize false alarms in complex visual environments.

---

## 📁 Repository Structure

```text
├── Automated Surveillance Weapon Detection using OpenCV.py  # Main execution script
├── cascade.xml                                             # Custom Haar Cascade model for weapon detection
├── haarcascade_frontalface_default.xml                    # Pre-trained Haar Cascade model for face detection
├── pyproject.toml                                          # Project configuration & metadata
└── README.md                                               # Project documentation
```

---

## 🛠️ Prerequisites & Installation

### 1. Requirements
Ensure you have **Python 3.8+** installed on your system.

### 2. Clone the Repository
```bash
git clone https://github.com/your-username/automated-surveillance-weapon-detection.git
cd automated-surveillance-weapon-detection
```

### 3. Install Dependencies
Install the required Python libraries:
```bash
pip install opencv-python imutils
```

---

## 🚀 Usage

To start the real-time surveillance feed, execute the main Python script:

```bash
python "Automated Surveillance Weapon Detection using OpenCV.py"
```

### 🎛️ Controls
- Press **`q`** while focusing on the video window to safely stop the stream and terminate the program.

---

## ⚙️ Fine-Tuning Detection Parameters

Depending on your lighting conditions, camera resolution, and environmental background, you can adjust the following parameters inside the script:

```python
guns = gun_cascade.detectMultiScale(
    gray, 
    scaleFactor=1.3, 
    minNeighbors=20, 
    minSize=(100, 100)
)
```

| Parameter | Purpose | Recommended Adjustment |
| :--- | :--- | :--- |
| `scaleFactor` | Specifies how much the image size is reduced at each image scale. | Lower (e.g., `1.1` - `1.2`) increases detection sensitivity but slows performance. |
| `minNeighbors` | Higher values reduce false positives by requiring more overlapping bounding boxes. | Increase to `25-30` if getting false alarms; decrease to `12-15` if target is missed. |
| `minSize` | Minimum possible object size to detect. | Increase `(150, 150)` to ignore smaller background objects. |

---

## 🔮 Future Roadmap

- [ ] **YOLOv8 Integration:** Upgrade detection model to Deep Learning (YOLOv8/PyTorch) for higher accuracy.
- [ ] **Audio & Alarm Alert:** Trigger audible sound alarms upon threat detection.
- [ ] **Automated Notifications:** Send instant SMS/Email/Telegram alerts with captured frame snapshots.
- [ ] **Multi-Camera Support:** Enable simultaneous monitoring across multiple IP camera feeds.

---

## 📜 License

Distributed under the **MIT License**. See `LICENSE` for more details.

---

## 🤝 Contributing

Contributions, issues, and feature requests are welcome! Feel free to check the issues page or submit a pull request.
