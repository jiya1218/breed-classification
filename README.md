# 🧬 BreedVision AI: Advanced Breed Classification System

[![Python](https://img.shields.io/badge/Python-3.9+-3776AB?style=flat&logo=python&logoColor=white)](https://www.python.org/)
[![TensorFlow](https://img.shields.io/badge/TensorFlow-2.x-FF6F00?style=flat&logo=tensorflow&logoColor=white)](https://www.tensorflow.org/)
[![Flask](https://img.shields.io/badge/Flask-3.0+-000000?style=flat&logo=flask&logoColor=white)](https://flask.palletsprojects.com/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

**BreedVision AI** is a professional-grade animal breed classification system designed to identify dog and cattle breeds with high precision. Combining state-of-the-art Deep Learning (CNN) with real-time Object Detection (YOLOv8), BreedVision provides not just a prediction, but a visual explanation of why the AI made its decision.

---

## ✨ Key Features

- **🐾 Dual Species Recognition**: Specialized models for **50+ Dog breeds** and **15+ Cattle breeds**.
- **🔍 Multi-Animal Detection**: Powered by **YOLOv8**, the system can detect and isolate multiple animals in a single frame.
- **👁️ AI Explainability (Grad-CAM)**: Generates heatmaps to show exactly which physical features (ears, muzzle, coat pattern) the AI focused on.
- **📊 Rich Breed Profiles**: Instantly access temperament, size, life span, origin, and care requirements for identified breeds.
- **💻 Modern UI/UX**: A sleek, responsive web interface with smooth animations and drag-and-drop support.
- **⚡ High Performance**: Optimized inference pipeline for real-time results.

---

## 🛠️ Technology Stack

| Component | Technology |
| :--- | :--- |
| **Backend** | Python, Flask, Flask-CORS |
| **Deep Learning** | TensorFlow, Keras (CNN), YOLOv8 (Ultralytics) |
| **Computer Vision** | OpenCV, PIL (Pillow), NumPy |
| **Frontend** | HTML5, CSS3 (Vanilla), JavaScript (ES6+) |
| **UI Components** | Font Awesome, Animate.css |

---

## 🚀 Getting Started

### Prerequisites
- Python 3.9 or higher
- Modern web browser (Chrome, Firefox, Edge)

### Installation

1. **Clone the repository:**
   ```bash
   git clone https://github.com/your-username/breed-classification-app.git
   cd breed-classification-app
   ```

2. **Set up the Backend:**
   ```bash
   # Navigate to backend directory
   cd backend
   
   # Create a virtual environment
   python -m venv .venv
   
   # Activate virtual environment
   # On Windows:
   .venv\Scripts\activate
   # On macOS/Linux:
   source .venv/bin/activate
   
   # Install dependencies
   pip install -r ../requirements.txt
   ```

3. **Download Models:**
   Ensure the following model files are present in `backend/model/`:
   - `best_model_combined.keras` (Dog Model)
   - `best_model_cattle.keras` (Cattle Model)
   - `yolov8n.pt` / `yolov8s.pt` (Detection Models)

---

## 🎮 Usage

1. **Start the Backend Server:**
   ```bash
   cd backend
   python server.py
   ```
   The server will start on `http://localhost:5000`.

2. **Launch the Frontend:**
   - Open `frontend/index.html` directly in your browser.
   - *Note:* For the best experience, serve it using a local server (e.g., Live Server in VS Code).

3. **Analyze an Image:**
   - Select the animal category (Dogs or Cattle).
   - Drag and drop or browse for an image.
   - Click **Analyze Image** and wait for the AI to process the results.
   - Explore the **Heatmap** and **Breed Profile** for detailed insights.

---

## 📂 Project Structure

```text
breed-classification-app/
├── backend/
│   ├── detection/          # YOLOv8 detection logic
│   ├── model/              # Pre-trained .keras and .pt models
│   ├── uploads/            # Temporary storage for processed images
│   ├── server.py           # Main Flask API
│   ├── dog_classifier.py   # Dog breed inference logic
│   └── label_map.json      # Breed class mapping
├── frontend/
│   ├── index.html          # Web interface structure
│   ├── style.css           # Modern design & glassmorphism
│   └── app.js              # Frontend logic & API interaction
├── requirements.txt        # Project dependencies
└── README.md               # Documentation
```

---

## 🧪 Research & Development

The classification models were trained using **Transfer Learning** on the **Stanford Dogs Dataset** and custom **Cattle Breed Datasets**. The architecture utilizes **MobileNetV2/ResNet50** backbones for a balance between accuracy and speed.

---

## 📄 License

Distributed under the MIT License. See `LICENSE` for more information.

---

## 👤 Author

**Your Name**
- GitHub: [@your-username](https://github.com/your-username)
- Project Link: [BreedVision AI](https://github.com/your-username/breed-classification-app)

*Final Year Project - Computer Science & Engineering*
