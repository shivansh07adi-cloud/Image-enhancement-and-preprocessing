"""
Image Enhancement & Preprocessing System
=========================================
Author: Your Name
Description: A Streamlit-based application for image enhancement and preprocessing
             using OpenCV. Supports multiple enhancement techniques with real-time
             before/after comparison.
"""

import streamlit as st
import cv2
import numpy as np
from PIL import Image
import io
import time
from src.enhancer import ImageEnhancer
from src.preprocessor import ImagePreprocessor
from src.utils import pil_to_cv2, cv2_to_pil, get_image_info

# ─── Page Config ────────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="Image Enhancement System",
    page_icon="🔬",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ─── Custom CSS ─────────────────────────────────────────────────────────────────
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Space+Mono:wght@400;700&family=Inter:wght@300;400;600&display=swap');

    html, body, [class*="css"] {
        font-family: 'Inter', sans-serif;
    }
    .main-title {
        font-family: 'Space Mono', monospace;
        font-size: 2.2rem;
        font-weight: 700;
        background: linear-gradient(135deg, #00d4ff, #0077ff);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        margin-bottom: 0.2rem;
    }
    .subtitle {
        color: #888;
        font-size: 0.95rem;
        margin-bottom: 2rem;
    }
    .metric-card {
        background: #1a1a2e;
        border: 1px solid #2a2a4a;
        border-radius: 12px;
        padding: 1rem;
        text-align: center;
    }
    .section-header {
        font-family: 'Space Mono', monospace;
        font-size: 1rem;
        color: #00d4ff;
        text-transform: uppercase;
        letter-spacing: 2px;
        border-bottom: 1px solid #2a2a4a;
        padding-bottom: 0.5rem;
        margin-bottom: 1rem;
    }
    .stButton > button {
        background: linear-gradient(135deg, #00d4ff, #0077ff);
        color: white;
        border: none;
        border-radius: 8px;
        padding: 0.5rem 1.5rem;
        font-weight: 600;
        width: 100%;
        transition: all 0.3s ease;
    }
    .stButton > button:hover {
        transform: translateY(-2px);
        box-shadow: 0 8px 20px rgba(0,119,255,0.3);
    }
    .info-box {
        background: #0d1117;
        border-left: 3px solid #00d4ff;
        border-radius: 0 8px 8px 0;
        padding: 0.8rem 1rem;
        margin: 0.5rem 0;
        font-size: 0.85rem;
        color: #ccc;
    }
    div[data-testid="stImage"] img {
        border-radius: 10px;
        border: 1px solid #2a2a4a;
    }
</style>
""", unsafe_allow_html=True)

# ─── Header ─────────────────────────────────────────────────────────────────────
st.markdown('<div class="main-title">🔬 Image Enhancement & Preprocessing</div>', unsafe_allow_html=True)
st.markdown('<div class="subtitle">OpenCV-powered computer vision pipeline · Real-time processing · Before/After comparison</div>', unsafe_allow_html=True)

# ─── Sidebar ────────────────────────────────────────────────────────────────────
with st.sidebar:
    st.markdown('<div class="section-header">⚙️ Pipeline Config</div>', unsafe_allow_html=True)

    st.markdown("**📂 Upload Image**")
    uploaded_file = st.file_uploader("", type=["jpg", "jpeg", "png", "bmp", "tiff"])

    st.markdown("---")
    st.markdown('<div class="section-header">🎨 Enhancement</div>', unsafe_allow_html=True)

    technique = st.selectbox("Select Technique", [
        "Brightness & Contrast",
        "Histogram Equalization",
        "CLAHE (Adaptive Equalization)",
        "Gamma Correction",
        "Sharpening",
        "Noise Reduction (Gaussian)",
        "Noise Reduction (Median)",
        "Bilateral Filter",
        "Edge Detection (Canny)",
        "Emboss Effect",
        "Pencil Sketch",
        "HDR Effect",
    ])

    st.markdown("---")
    st.markdown('<div class="section-header">🔧 Parameters</div>', unsafe_allow_html=True)

    params = {}

    if technique == "Brightness & Contrast":
        params["brightness"] = st.slider("Brightness", -100, 100, 0)
        params["contrast"] = st.slider("Contrast", 0.1, 3.0, 1.0, 0.1)

    elif technique == "Gamma Correction":
        params["gamma"] = st.slider("Gamma Value", 0.1, 3.0, 1.0, 0.1)
        st.markdown('<div class="info-box">γ < 1 brightens, γ > 1 darkens the image</div>', unsafe_allow_html=True)

    elif technique == "Sharpening":
        params["intensity"] = st.slider("Sharpening Intensity", 1, 5, 2)

    elif technique == "Noise Reduction (Gaussian)":
        params["kernel_size"] = st.slider("Kernel Size (odd)", 1, 31, 5, 2)
        params["sigma"] = st.slider("Sigma", 0.1, 5.0, 1.0, 0.1)

    elif technique == "Noise Reduction (Median)":
        params["kernel_size"] = st.slider("Kernel Size (odd)", 1, 31, 5, 2)

    elif technique == "Bilateral Filter":
        params["d"] = st.slider("Diameter", 1, 20, 9)
        params["sigma_color"] = st.slider("Sigma Color", 10, 150, 75)
        params["sigma_space"] = st.slider("Sigma Space", 10, 150, 75)
        st.markdown('<div class="info-box">Bilateral preserves edges while reducing noise</div>', unsafe_allow_html=True)

    elif technique == "Edge Detection (Canny)":
        params["threshold1"] = st.slider("Lower Threshold", 0, 255, 50)
        params["threshold2"] = st.slider("Upper Threshold", 0, 255, 150)

    elif technique == "CLAHE (Adaptive Equalization)":
        params["clip_limit"] = st.slider("Clip Limit", 1.0, 10.0, 2.0, 0.5)
        params["tile_size"] = st.slider("Tile Grid Size", 2, 16, 8)

    st.markdown("---")
    st.markdown('<div class="section-header">🖼️ Preprocessing</div>', unsafe_allow_html=True)

    apply_grayscale = st.checkbox("Convert to Grayscale")
    apply_resize = st.checkbox("Resize Image")
    if apply_resize:
        resize_w = st.number_input("Width (px)", 50, 2000, 640)
        resize_h = st.number_input("Height (px)", 50, 2000, 480)

    apply_rotate = st.checkbox("Rotate Image")
    if apply_rotate:
        rotation_angle = st.slider("Rotation Angle (°)", -180, 180, 0)

    apply_flip = st.checkbox("Flip Image")
    if apply_flip:
        flip_dir = st.radio("Flip Direction", ["Horizontal", "Vertical", "Both"])

    apply_denoise = st.checkbox("Fast Non-Local Means Denoising")

# ─── Main Processing Area ────────────────────────────────────────────────────────
if uploaded_file is None:
    st.markdown("---")
    col1, col2, col3 = st.columns([1, 2, 1])
    with col2:
        st.info("👆 Upload an image from the sidebar to get started")
        st.markdown("""
        **Supported formats:** JPG, JPEG, PNG, BMP, TIFF

        **What this system does:**
        - 🎨 12+ image enhancement techniques
        - 🔧 Preprocessing pipeline (resize, rotate, flip, grayscale)
        - 📊 Real-time before/after comparison
        - 📈 Image statistics & metadata
        - 💾 Download processed result
        """)
else:
    # Load image
    pil_image = Image.open(uploaded_file)
    cv_image = pil_to_cv2(pil_image)

    # Apply preprocessing
    preprocessor = ImagePreprocessor(cv_image)

    if apply_grayscale:
        preprocessor.to_grayscale()
    if apply_resize:
        preprocessor.resize(int(resize_w), int(resize_h))
    if apply_rotate:
        preprocessor.rotate(rotation_angle)
    if apply_flip:
        direction_map = {"Horizontal": 1, "Vertical": 0, "Both": -1}
        preprocessor.flip(direction_map[flip_dir])
    if apply_denoise:
        preprocessor.fast_denoise()

    preprocessed_img = preprocessor.get_image()

    # Apply enhancement
    enhancer = ImageEnhancer(preprocessed_img)

    with st.spinner("Processing image..."):
        time.sleep(0.1)  # slight pause for UX

        if technique == "Brightness & Contrast":
            result = enhancer.brightness_contrast(params["brightness"], params["contrast"])
        elif technique == "Histogram Equalization":
            result = enhancer.histogram_equalization()
        elif technique == "CLAHE (Adaptive Equalization)":
            result = enhancer.clahe(params["clip_limit"], params["tile_size"])
        elif technique == "Gamma Correction":
            result = enhancer.gamma_correction(params["gamma"])
        elif technique == "Sharpening":
            result = enhancer.sharpen(params["intensity"])
        elif technique == "Noise Reduction (Gaussian)":
            ks = params["kernel_size"]
            if ks % 2 == 0:
                ks += 1
            result = enhancer.gaussian_blur(ks, params["sigma"])
        elif technique == "Noise Reduction (Median)":
            ks = params["kernel_size"]
            if ks % 2 == 0:
                ks += 1
            result = enhancer.median_blur(ks)
        elif technique == "Bilateral Filter":
            result = enhancer.bilateral_filter(params["d"], params["sigma_color"], params["sigma_space"])
        elif technique == "Edge Detection (Canny)":
            result = enhancer.canny_edge(params["threshold1"], params["threshold2"])
        elif technique == "Emboss Effect":
            result = enhancer.emboss()
        elif technique == "Pencil Sketch":
            result = enhancer.pencil_sketch()
        elif technique == "HDR Effect":
            result = enhancer.hdr_effect()
        else:
            result = preprocessed_img

    # ─── Display Results ──────────────────────────────────────────────────────────
    st.markdown('<div class="section-header">📸 Before / After Comparison</div>', unsafe_allow_html=True)

    col_orig, col_result = st.columns(2)
    with col_orig:
        st.markdown("**🔵 Original**")
        st.image(cv2_to_pil(cv_image), use_column_width=True)
    with col_result:
        st.markdown(f"**🟢 After: {technique}**")
        result_pil = cv2_to_pil(result)
        st.image(result_pil, use_column_width=True)

    # ─── Image Stats ─────────────────────────────────────────────────────────────
    st.markdown("---")
    st.markdown('<div class="section-header">📊 Image Statistics</div>', unsafe_allow_html=True)

    orig_info = get_image_info(cv_image)
    result_info = get_image_info(result)

    col1, col2, col3, col4, col5, col6 = st.columns(6)
    metrics = [
        ("Width", f"{orig_info['width']}px", f"{result_info['width']}px"),
        ("Height", f"{orig_info['height']}px", f"{result_info['height']}px"),
        ("Channels", orig_info['channels'], result_info['channels']),
        ("Mean Brightness", f"{orig_info['mean']:.1f}", f"{result_info['mean']:.1f}"),
        ("Std Dev", f"{orig_info['std']:.1f}", f"{result_info['std']:.1f}"),
        ("Min / Max", f"{orig_info['min']}/{orig_info['max']}", f"{result_info['min']}/{result_info['max']}"),
    ]
    for col, (label, orig_val, res_val) in zip([col1, col2, col3, col4, col5, col6], metrics):
        with col:
            st.metric(label=f"{label} (orig)", value=orig_val, delta=None)
            st.metric(label=f"{label} (result)", value=res_val, delta=None)

    # ─── Download ────────────────────────────────────────────────────────────────
    st.markdown("---")
    col_dl1, col_dl2, col_dl3 = st.columns([1, 1, 2])
    with col_dl1:
        buf = io.BytesIO()
        result_pil.save(buf, format="PNG")
        st.download_button(
            "💾 Download Result (PNG)",
            data=buf.getvalue(),
            file_name=f"enhanced_{technique.replace(' ', '_').lower()}.png",
            mime="image/png"
        )
    with col_dl2:
        buf_jpg = io.BytesIO()
        result_pil.convert("RGB").save(buf_jpg, format="JPEG", quality=95)
        st.download_button(
            "💾 Download Result (JPG)",
            data=buf_jpg.getvalue(),
            file_name=f"enhanced_{technique.replace(' ', '_').lower()}.jpg",
            mime="image/jpeg"
        )

# ─── Footer ─────────────────────────────────────────────────────────────────────
st.markdown("---")
st.markdown(
    '<div style="text-align:center; color:#555; font-size:0.8rem;">'
    'Image Enhancement & Preprocessing System · Built with Python + OpenCV + Streamlit'
    '</div>',
    unsafe_allow_html=True
)
