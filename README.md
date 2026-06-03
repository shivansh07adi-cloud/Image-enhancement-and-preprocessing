# 🔬 Image Enhancement & Preprocessing System

A Python + OpenCV + Streamlit application for image enhancement and preprocessing with real-time before/after comparison.

---

## 🚀 Quick Start

### Step 1: Install Python
Make sure Python 3.9+ is installed. Check with:
```bash
python --version
```

### Step 2: Install Dependencies
Open terminal in the project folder and run:
```bash
pip install -r requirements.txt
```

### Step 3: Run the App
```bash
streamlit run app.py
```

The app will open in your browser at `http://localhost:8501`

---

## ✨ Features

### Enhancement Techniques (12)
| Technique | What it does |
|-----------|-------------|
| Brightness & Contrast | Linearly adjust image exposure |
| Histogram Equalization | Spread pixel values for better contrast |
| CLAHE | Adaptive equalization — great for uneven lighting |
| Gamma Correction | Non-linear brightness adjustment |
| Sharpening | Unsharp masking to bring out details |
| Gaussian Blur | Smooth noise using Gaussian kernel |
| Median Blur | Remove salt-and-pepper noise |
| Bilateral Filter | Smooth while keeping edges sharp |
| Canny Edge Detection | Detect and highlight edges |
| Emboss Effect | 3D raised artistic effect |
| Pencil Sketch | Convert to pencil drawing style |
| HDR Effect | Boost local contrast for HDR look |

### Preprocessing Operations (5)
- **Grayscale Conversion** — remove color information
- **Resize** — change image dimensions
- **Rotate** — rotate by any angle
- **Flip** — mirror horizontally, vertically, or both
- **Fast Denoising** — Non-Local Means noise removal

---

## 📁 Project Structure

```
image_enhancement/
├── app.py              # Streamlit UI (main entry point)
├── requirements.txt    # Dependencies
├── README.md           # This file
├── src/
│   ├── enhancer.py     # 12 image enhancement techniques
│   ├── preprocessor.py # 5 preprocessing operations
│   └── utils.py        # Helper functions
└── docs/
    └── SYSTEM_DESIGN.md  # Full system design document
```

---

## 🛠 Tech Stack
- **Python 3.9+**
- **OpenCV 4.9+** — Image processing core
- **Streamlit 1.32+** — Web UI
- **NumPy** — Array operations
- **Pillow** — Image I/O

---

## 💡 How to Use

1. Run `streamlit run app.py`
2. Upload an image (JPG, PNG, BMP, TIFF) from the sidebar
3. Optionally apply preprocessing (resize, rotate, flip, etc.)
4. Select an enhancement technique from the dropdown
5. Adjust the parameters using sliders
6. See the before/after comparison in real-time
7. Download the result as PNG or JPG
