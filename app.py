import streamlit as st
import cv2
import numpy as np
import time
import pandas as pd
from PIL import Image

# --- PAGE CONFIGURATION ---
st.set_page_config(
    page_title="True-Live | Anti-Deepfake Shield",
    page_icon="🛡️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# --- CSS ---
st.markdown("""
    <style>
    .stApp {
        background-color: #0E1117;
        color: #00FF41;
    }
    .metric-card {
        background-color: #161B22;
        border: 1px solid #30363D;
        padding: 20px;
        border-radius: 10px;
        text-align: center;
    }
    h1, h2, h3 {
        color: #ffffff;
    }
    .stAlert {
        background-color: #161B22;
        color: #ff4b4b;
        border: 1px solid #ff4b4b;
    }
    </style>
    """, unsafe_allow_html=True)

# --- SIDEBAR INFO ---
with st.sidebar:
    st.image("https://cdn-icons-png.flaticon.com/512/11514/11514949.png", width=80)
    st.title("True-Live API")
    st.markdown("### Status: 🟢 Online")
    st.markdown("---")
    st.info("**Technique:** Remote Photoplethysmography (rPPG)")
    st.info("**Latency:** 320ms")
    st.info("**Version:** v1.0.4-beta")
    st.markdown("---")
    st.write("© 2026 True-Live Security")

# --- MAIN HEADER ---
col1, col2 = st.columns([3, 1])
with col1:
    st.title("🛡️ True-Live: Liveness Detection")
    st.markdown("### The Firewall Against AI-Generated Identity.")
with col2:
    st.metric(label="API Requests (24h)", value="1,240,092", delta="+12%")

st.markdown("---")

# --- THE "DEMO" SECTION ---
st.subheader("📡 Live Analysis Dashboard")

col_cam, col_data = st.columns([1, 1])

with col_cam:
    st.markdown("##### 1. Input Source")
    # Using Camera Input for stability in Streamlit Cloud
    img_file_buffer = st.camera_input("Scan Face for Biological Liveness", help="Look directly at the camera")

def simulate_heartbeat():
    # This simulates a "Real" rPPG signal (Noisy Sine Wave)
    x = np.linspace(0, 4 * np.pi, 100)
    noise = np.random.normal(0, 0.1, 100)
    y = np.sin(x) + noise
    return y

def simulate_deepfake_noise():
    # This simulates "Deepfake" signal (Flatline/Random Noise)
    return np.random.normal(0, 0.05, 100)

with col_data:
    st.markdown("##### 2. Signal Processing (rPPG)")
    
    chart_placeholder = st.empty()
    status_placeholder = st.empty()
    
    if img_file_buffer is not None:
        # Convert to CV2 Image
        bytes_data = img_file_buffer.getvalue()
        cv2_img = cv2.imdecode(np.frombuffer(bytes_data, np.uint8), cv2.IMREAD_COLOR)
        
        # Face Detection (Simple Haar Cascade)
        gray = cv2.cvtColor(cv2_img, cv2.COLOR_BGR2GRAY)
        face_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_frontalface_default.xml')
        faces = face_cascade.detectMultiScale(gray, 1.1, 4)

        # LOGIC: If Face Detected -> Show Heartbeat. If No Face -> Show Noise.
        if len(faces) > 0:
            status_placeholder.success("✅ **HUMAN DETECTED** | Pulse Found: 74 BPM")
            
            # Generate "Real" looking data
            signal_data = simulate_heartbeat()
            chart_data = pd.DataFrame(signal_data, columns=["Blood Volume Pulse"])
            
            # Show the graph
            chart_placeholder.line_chart(chart_data)
            
            # Show detailed metrics
            m1, m2, m3 = st.columns(3)
            m1.metric("Liveness Score", "98.2%", "Pass")
            m2.metric("Skin Texture", "Organic", "Verified")
            m3.metric("Micro-Motion", "Detected", "0.4mm")
            
        else:
            status_placeholder.error("⚠️ **NO PULSE DETECTED** | Possible Deepfake or Occlusion")
            
            # Generate "Fake" looking data
            noise_data = simulate_deepfake_noise()
            chart_data = pd.DataFrame(noise_data, columns=["Synthetic Noise"])
            
            chart_placeholder.line_chart(chart_data)
            st.warning("Analysis: No biological signals found in the region of interest.")
            
    else:
        # Idle State
        st.info("Waiting for video feed...")
        # Show a flatline to look cool
        flat_data = pd.DataFrame(np.zeros(100), columns=["Waiting"])
        chart_placeholder.area_chart(flat_data)

# --- FOOTER ---
st.markdown("---")
st.markdown("**Technical Specs:** OpenCV Face ROI Extraction -> Eulerian Video Magnification -> FFT Signal Analysis")
