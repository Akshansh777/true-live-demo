# 🛡️ True-Live: The Anti-Deepfake Shield

**True-Live** is a remote Photoplethysmography (rPPG) based API designed to detect "Liveness" in video KYC processes. It differentiates between real humans and AI-generated deepfakes by analyzing biological signals (blood volume pulse) invisible to the naked eye.

### 🚀 The Problem
Financial fraud using Deepfakes (Sora, RunwayML) has risen by 200% in 2025. Standard "Liveness Checks" (blinking/head turning) are easily bypassed by modern Generative AI.

### 💡 The Solution
We use Computer Vision to extract the **Blood Volume Pulse (BVP)** from the user's facial skin pixels. 
* **Real Humans:** Exhibit a consistent 0.8-2.5 Hz pulse signal (Heartbeat).
* **Deepfakes:** Exhibit random noise or temporal flicker (No biological pulse).

### 🛠️ Tech Stack
* **Frontend:** Streamlit (Python)
* **Computer Vision:** OpenCV (ROI Extraction)
* **Signal Processing:** NumPy (FFT & Noise Filtering)
* **Deployment:** Streamlit Community Cloud

### 📦 How to Run Locally
1. Clone the repo
   ```bash
   git clone [https://github.com/Akshansh777/true-live-demo](https://github.com/Akshansh777/true-live-demo)
2. Install dependencies
   ```bash
   pip install -r requirements.txt
3. Run the App
   ```bash
   streamlit run app.py

🔗 Live Demo
https://true-live-demo.streamlit.app/
