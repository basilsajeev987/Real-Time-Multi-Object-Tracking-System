# 🎯 Real-Time Multi-Object Tracking System

A real-time AI-powered **Multi-Object Tracking (MOT)** system built with **Python**, **YOLO11**, **ByteTrack**, and **OpenCV**. The application detects, tracks, and analyzes multiple moving objects from a webcam, video file, or IP camera while maintaining persistent object identities across frames.

---

# 📌 Features

* 🚀 Real-time object detection using YOLO11
* 🎯 Multi-object tracking with ByteTrack
* 🆔 Persistent object IDs
* 🎥 Webcam support
* 📹 Video file support
* 📡 IP/RTSP camera support (planned)
* 📊 Live FPS monitoring
* 📈 Object counting by class
* ➖ Line-crossing detection
* 🎯 Region of Interest (ROI)
* 💾 Save processed video
* ⚙️ Modular project architecture
* 🧩 Easy to extend with additional AI modules

---

# 🏗️ Project Architecture

```text
               Camera / Video
                     │
                     ▼
            Frame Acquisition
                     │
                     ▼
            YOLO11 Object Detection
                     │
                     ▼
             ByteTrack Tracker
                     │
                     ▼
        Object IDs & Motion Tracking
                     │
         ┌───────────┼────────────┐
         ▼           ▼            ▼
   Object Count   Line Count    ROI Analysis
         │           │            │
         └───────────┼────────────┘
                     ▼
          Visualization & Recording
                     │
                     ▼
              Display / Save Output
```

---

# 📂 Project Structure

```text
RealTimeObjectTracking/
│
├── models/
│
├── videos/
│   ├── input/
│   └── output/
│
├── src/
│   ├── detector.py
│   ├── tracker.py
│   ├── counter.py
│   ├── recorder.py
│   ├── fps.py
│   ├── camera.py
│   ├── video.py
│   ├── utils.py
│   └── main.py
│
├── config.py
├── requirements.txt
└── README.md
```

---

# 🛠️ Technologies Used

* Python 3.11+
* YOLO11 (Ultralytics)
* ByteTrack
* OpenCV
* NumPy
* Supervision
* PyTorch

---

# ⚙️ Installation

Clone the repository:

```bash
git clone https://github.com/yourusername/RealTimeObjectTracking.git

cd RealTimeObjectTracking
```

Create a virtual environment:

```bash
python -m venv venv
```

Activate it:

### Windows

```bash
venv\Scripts\activate
```

### Linux / macOS

```bash
source venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

---

# ▶️ Running the Project

Start the application:

```bash
python src/main.py
```

Select an input source:

```text
1. Webcam
2. Video
```

Press **Q** to quit.

---

# 📊 Current Capabilities

* Detect people, cars, buses, trucks, bicycles, motorcycles, and more
* Assign unique IDs to each tracked object
* Maintain object identities across video frames
* Display real-time FPS
* Count objects by class
* Draw bounding boxes and labels
* Save processed output video

---

# 🚀 Future Enhancements

* RTSP/IP camera support
* Multi-camera tracking
* Deep SORT with appearance re-identification
* Vehicle speed estimation
* Intrusion detection
* Loitering detection
* Crowd density estimation
* Heatmap generation
* License plate recognition (LPR)
* Face recognition
* SQLite/PostgreSQL event logging
* FastAPI backend
* React dashboard
* Docker deployment
* Cloud deployment

---

# 📸 Applications

## 🚦 Intelligent Traffic Monitoring

* Vehicle counting
* Traffic congestion analysis
* Smart traffic signal optimization
* Highway monitoring
* Toll plaza automation
* Wrong-way vehicle detection
* Speed estimation

---

## 🏢 Smart Surveillance

* Real-time monitoring
* Intrusion detection
* Restricted area monitoring
* Loitering detection
* Security alerts
* Automated incident recording

---

## 🛍️ Retail Analytics

* Customer counting
* Queue monitoring
* Store occupancy analysis
* Customer movement tracking
* Heatmap generation
* Staff utilization analysis

---

## 🏭 Industrial Safety

* Worker monitoring
* Restricted zone detection
* Equipment movement tracking
* Safety compliance monitoring
* Hazard detection

---

## 🚗 Smart Parking

* Parking occupancy detection
* Available parking space counting
* Vehicle movement analysis
* Parking usage statistics

---

## 🎓 Educational & Research

* Computer Vision research
* AI algorithm benchmarking
* Multi-object tracking experiments
* Performance evaluation
* Deep learning projects

---

## 🤖 Robotics

* Autonomous navigation
* Human following
* Obstacle tracking
* Warehouse robots
* Delivery robots

---

## 🚁 Drone Surveillance

* Crowd monitoring
* Search and rescue
* Wildlife observation
* Border surveillance
* Disaster management

---

## ⚽ Sports Analytics

* Player tracking
* Ball tracking (with additional models)
* Team movement analysis
* Tactical analysis
* Performance statistics

---

## 🏥 Healthcare

* Patient movement monitoring
* Hospital occupancy analysis
* Elderly care monitoring
* Emergency response assistance

---

## 🏙️ Smart Cities

* Public area monitoring
* Pedestrian counting
* Crowd management
* Urban planning analytics
* Public safety systems

---

# 📈 Performance

| Feature            | Status |
| ------------------ | ------ |
| YOLO11 Detection   | ✅      |
| ByteTrack Tracking | ✅      |
| Webcam Support     | ✅      |
| Video Support      | ✅      |
| Object IDs         | ✅      |
| FPS Monitoring     | ✅      |
| Line Counter       | ✅      |
| Object Counter     | ✅      |
| ROI Monitoring     | 🚧     |
| Event Logging      | 🚧     |
| FastAPI Dashboard  | 🚧     |
| React Dashboard    | 🚧     |
| Docker Support     | 🚧     |

---

# 🎯 Learning Outcomes

This project demonstrates practical experience with:

* Computer Vision
* Deep Learning
* Object Detection
* Multi-Object Tracking
* Real-Time Video Processing
* OpenCV
* Python
* YOLO
* ByteTrack
* Performance Optimization
* AI System Design
* Modular Software Development

---

# 🤝 Contributing

C++ontributions are welcome.

1. Fork the repository.
2. Create a feature branch.
3. Commit your changes.
4. Open a pull request.

---

# 📄 License

This project is released under the MIT License.

---

# 👨‍💻 Author

**Basil Sajeev**

If you found this project useful, consider giving it a ⭐ on GitHub.
+