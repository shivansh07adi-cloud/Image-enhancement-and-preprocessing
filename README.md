<div align="center">

# 🔬 Image Enhancement & Preprocessing System

### A computer vision pipeline built with Python, OpenCV & Streamlit

[![Live Demo](https://img.shields.io/badge/🚀%20Live%20Demo-Streamlit-FF4B4B?style=for-the-badge)](https://image-enhancement-and-preprocessing-bwjmr2nxumbxsdfpmaoqye.streamlit.app/)
[![GitHub](https://img.shields.io/badge/GitHub-Source%20Code-181717?style=for-the-badge&logo=github)](https://github.com/shivansh07adi-cloud/Image-enhancement-and-preprocessing)
[![Python](https://img.shields.io/badge/Python-3.10+-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://python.org)
[![OpenCV](https://img.shields.io/badge/OpenCV-4.9+-5C3EE8?style=for-the-badge&logo=opencv&logoColor=white)](https://opencv.org)

**Upload any image → Apply 12+ enhancement techniques → Compare before/after → Download result**

[🌐 Try Live App](https://image-enhancement-and-preprocessing-bwjmr2nxumbxsdfpmaoqye.streamlit.app/) · [📄 System Design](docs/SYSTEM_DESIGN.md) · [🐛 Report Bug](https://github.com/shivansh07adi-cloud/Image-enhancement-and-preprocessing/issues)

</div>

---

## 📸 Overview

This application provides a full image enhancement and preprocessing pipeline through a clean, browser-based UI. Built with OpenCV for processing and Streamlit for the interface, it supports real-time parameter tuning with instant before/after comparison.

---

## ✨ Features

### 🎨 12 Enhancement Techniques

| Technique | Description |
|-----------|-------------|
| **Brightness & Contrast** | Linear exposure adjustment |
| **Histogram Equalization** | Global contrast improvement |
| **CLAHE** | Adaptive equalization for uneven lighting |
| **Gamma Correction** | Non-linear brightness correction |
| **Sharpening** | Unsharp masking to bring out fine details |
| **Gaussian Blur** | Smooth noise using Gaussian kernel |
| **Median Blur** | Removes salt-and-pepper noise |
| **Bilateral Filter** | Edge-preserving noise smoothing |
| **Canny Edge Detection** | Highlight structural edges |
| **Emboss Effect** | 3D raised artistic effect |
| **Pencil Sketch** | Convert to pencil drawing style |
| **HDR Effect** | Boost local contrast for HDR look |

### 🔧 5 Preprocessing Operations

- **Grayscale Conversion** — Remove color, keep structure
- **Resize** — Set exact dimensions in pixels
- **Rotate** — Rotate by any angle (-180° to 180°)
- **Flip** — Mirror horizontally, vertically, or both
- **Fast Denoising** — Non-Local Means noise removal

### 📊 Additional Capabilities
- Real-time before/after comparison side by side
- Image statistics (mean, std dev, min/max, dimensions)
- Download result as PNG or JPG
- Supports JPG, JPEG, PNG, BMP, TIFF formats

---

## 🚀 Run Locally

```bash
# 1. Clone the repository
git clone https://github.com/shivansh07adi-cloud/Image-enhancement-and-preprocessing.git
cd Image-enhancement-and-preprocessing

# 2. Install dependencies
pip install -r requirements.txt

# 3. Run the app
streamlit run app.py
```

App opens at **http://localhost:8501**

> **Windows users:** If `streamlit` is not recognized, use:
> ```bash
> python -m streamlit run app.py
> ```

---

## 📁 Project Structure

```
├── app.py                  # Main Streamlit application
├── requirements.txt        # Python dependencies
├── src/
│   ├── enhancer.py         # 12 image enhancement techniques
│   ├── preprocessor.py     # 5 preprocessing operations
│   └── utils.py            # Format conversion & image stats
└── docs/
    └── SYSTEM_DESIGN.md    # Architecture & system design document
```

---

## 🛠 Tech Stack

| Technology | Version | Purpose |
|------------|---------|---------|
| Python | 3.10+ | Core language |
| OpenCV | 4.9+ | Image processing engine |
| Streamlit | 1.32+ | Web UI framework |
| NumPy | 1.26+ | Array & pixel operations |
| Pillow | 10.0+ | Image I/O & format support |

---

## 💡 How to Use

1. Open the [live app](https://image-enhancement-and-preprocessing-bwjmr2nxumbxsdfpmaoqye.streamlit.app/) or run locally
2. Upload an image from the **sidebar**
3. Optionally apply **preprocessing** (resize, rotate, flip, grayscale)
4. Select an **enhancement technique** from the dropdown
5. Tune parameters using the **sliders**
6. View the **before/after comparison** in real-time
7. **Download** the processed result as PNG or JPG

---

## 📐 System Design

The full system design document including architecture diagram, class diagrams, data flow, and use case diagram is available here → [docs/SYSTEM_DESIGN.md](docs/SYSTEM_DESIGN.md)

---

<div align="center">

Built with Python + OpenCV + Streamlit

</div>

7. Download the result as PNG or JPG
