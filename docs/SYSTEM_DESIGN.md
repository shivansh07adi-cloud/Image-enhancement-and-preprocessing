# System Design Document
## Image Enhancement & Preprocessing System

---

## 1. Overview

### 1.1 Purpose
A local desktop application built with Python, OpenCV, and Streamlit that allows users to upload images, apply a variety of enhancement and preprocessing operations, compare results in real-time, and download the processed output.

### 1.2 Goals
- Demonstrate practical use of OpenCV image processing techniques
- Provide an intuitive UI for non-technical users
- Ensure modularity and clean code for easy extension
- Support multiple enhancement techniques with configurable parameters

---

## 2. System Architecture

```
┌─────────────────────────────────────────────────────────────┐
│                      USER INTERFACE                          │
│                   (Streamlit Web App)                        │
│   ┌─────────────────┐         ┌──────────────────────────┐  │
│   │   Sidebar Panel  │         │     Main Display Area    │  │
│   │  - File Upload   │         │  - Original Image        │  │
│   │  - Technique     │         │  - Enhanced Image        │  │
│   │    Selector      │         │  - Image Stats           │  │
│   │  - Parameters    │         │  - Download Buttons      │  │
│   │  - Preprocessing │         │                          │  │
│   └────────┬─────────┘         └──────────────────────────┘  │
│            │ User Input                   ▲ Processed Image   │
└────────────┼─────────────────────────────┼───────────────────┘
             │                             │
             ▼                             │
┌─────────────────────────────────────────────────────────────┐
│                    PROCESSING PIPELINE                       │
│                                                              │
│   ┌────────────┐    ┌─────────────────┐    ┌─────────────┐  │
│   │  Image     │───>│  Preprocessor   │───>│  Enhancer   │  │
│   │  Loader    │    │  (src/          │    │  (src/      │  │
│   │  (PIL)     │    │  preprocessor)  │    │  enhancer)  │  │
│   └────────────┘    └─────────────────┘    └─────────────┘  │
│         │                   │                      │         │
│    pil_to_cv2()         Operations:           Techniques:    │
│    (src/utils)          - Grayscale           - Brightness   │
│                         - Resize              - CLAHE        │
│                         - Rotate              - Sharpen      │
│                         - Flip                - Edge Detect  │
│                         - Denoise             - HDR, etc.    │
└─────────────────────────────────────────────────────────────┘
```

---

## 3. Module Design

### 3.1 Module Overview

| Module | File | Responsibility |
|--------|------|----------------|
| App Entry Point | `app.py` | Streamlit UI, user interaction, rendering |
| Enhancer | `src/enhancer.py` | All image enhancement techniques |
| Preprocessor | `src/preprocessor.py` | Preprocessing operations |
| Utils | `src/utils.py` | Format conversion, image statistics |

---

### 3.2 Class: ImageEnhancer

**File:** `src/enhancer.py`

**Purpose:** Applies enhancement techniques to a stored image without mutating the original.

**Constructor:**
```python
ImageEnhancer(image: np.ndarray)
```

**Methods:**

| Method | Parameters | Returns | Description |
|--------|------------|---------|-------------|
| `brightness_contrast()` | brightness: int, contrast: float | np.ndarray | Linear brightness/contrast adjustment |
| `histogram_equalization()` | — | np.ndarray | Global histogram equalization |
| `clahe()` | clip_limit: float, tile_size: int | np.ndarray | Adaptive histogram equalization |
| `gamma_correction()` | gamma: float | np.ndarray | Non-linear brightness correction |
| `sharpen()` | intensity: int | np.ndarray | Unsharp masking sharpening |
| `gaussian_blur()` | kernel_size: int, sigma: float | np.ndarray | Gaussian noise reduction |
| `median_blur()` | kernel_size: int | np.ndarray | Salt-and-pepper noise reduction |
| `bilateral_filter()` | d, sigma_color, sigma_space | np.ndarray | Edge-preserving smoothing |
| `canny_edge()` | threshold1: int, threshold2: int | np.ndarray | Edge detection |
| `emboss()` | — | np.ndarray | Emboss artistic effect |
| `pencil_sketch()` | — | np.ndarray | Pencil sketch effect |
| `hdr_effect()` | — | np.ndarray | HDR detail enhancement |

---

### 3.3 Class: ImagePreprocessor

**File:** `src/preprocessor.py`

**Purpose:** Applies sequential preprocessing operations before enhancement.

**Constructor:**
```python
ImagePreprocessor(image: np.ndarray)
```

**Methods:**

| Method | Parameters | Returns | Description |
|--------|------------|---------|-------------|
| `to_grayscale()` | — | None (mutates) | BGR → Grayscale conversion |
| `resize()` | width: int, height: int | None (mutates) | Resize with smart interpolation |
| `rotate()` | angle: float | None (mutates) | Rotate around center |
| `flip()` | flip_code: int | None (mutates) | Flip horizontal/vertical/both |
| `fast_denoise()` | — | None (mutates) | Non-Local Means Denoising |
| `get_image()` | — | np.ndarray | Return current image state |

---

## 4. Data Flow

```
User uploads image (JPG/PNG/BMP/TIFF)
        │
        ▼
PIL.Image.open() → pil_to_cv2() → np.ndarray (BGR)
        │
        ▼
ImagePreprocessor(image)
  ├── [optional] to_grayscale()
  ├── [optional] resize(w, h)
  ├── [optional] rotate(angle)
  ├── [optional] flip(code)
  └── [optional] fast_denoise()
        │
        ▼ preprocessed_image
ImageEnhancer(preprocessed_image)
  └── apply selected technique (e.g. clahe(), sharpen(), etc.)
        │
        ▼ result (np.ndarray)
cv2_to_pil(result) → PIL Image → st.image() / download
```

---

## 5. Use Case Diagram

```
                    ┌─────────────────────────────┐
                    │   Image Enhancement System   │
                    │                              │
  ┌──────┐          │  ┌─────────────────────────┐ │
  │      │──Upload──┼─>│  UC1: Upload Image       │ │
  │      │          │  └─────────────────────────┘ │
  │      │          │                              │
  │      │          │  ┌─────────────────────────┐ │
  │      │──Select──┼─>│  UC2: Select Technique   │ │
  │      │          │  └─────────────────────────┘ │
  │ User │          │                              │
  │      │          │  ┌─────────────────────────┐ │
  │      │──Adjust──┼─>│  UC3: Configure Params   │ │
  │      │          │  └─────────────────────────┘ │
  │      │          │                              │
  │      │          │  ┌─────────────────────────┐ │
  │      │──View────┼─>│  UC4: Compare Before/    │ │
  │      │          │  │       After              │ │
  │      │          │  └─────────────────────────┘ │
  │      │          │                              │
  │      │          │  ┌─────────────────────────┐ │
  │      │──Download┼─>│  UC5: Download Result    │ │
  └──────┘          │  └─────────────────────────┘ │
                    └─────────────────────────────┘
```

---

## 6. Technology Stack

| Component | Technology | Version | Reason |
|-----------|-----------|---------|--------|
| UI Framework | Streamlit | ≥1.32 | Rapid web UI, no frontend code needed |
| Image Processing | OpenCV | ≥4.9 | Industry-standard CV library |
| Array Operations | NumPy | ≥1.26 | Efficient pixel-level operations |
| Image I/O | Pillow (PIL) | ≥10.0 | Wide format support, Streamlit compatibility |
| Language | Python | ≥3.9 | Readable, rich ecosystem |

---

## 7. Project Structure

```
image_enhancement/
│
├── app.py                  # Main Streamlit application entry point
│
├── src/
│   ├── __init__.py
│   ├── enhancer.py         # ImageEnhancer class (12 techniques)
│   ├── preprocessor.py     # ImagePreprocessor class (5 operations)
│   └── utils.py            # Format conversion + image statistics
│
├── docs/
│   └── SYSTEM_DESIGN.md    # This document
│
├── requirements.txt        # Python dependencies
└── README.md               # Setup and run instructions
```

---

## 8. Non-Functional Requirements

| Requirement | Target |
|-------------|--------|
| Processing Speed | < 2 seconds for any single operation on images up to 4K |
| Supported Formats | JPG, JPEG, PNG, BMP, TIFF |
| Platform | Any OS with Python 3.9+ (Windows/Mac/Linux) |
| Network | 100% local — no internet required after installation |
| Memory | Operates on copies; original image never mutated |

---

## 9. Design Decisions

### Why Streamlit over Tkinter?
Streamlit provides a browser-based UI that looks modern and professional. No knowledge of GUI frameworks required. Sliders, file uploaders, and image display are built-in.

### Why process copies of the image?
Both `ImageEnhancer` and `ImagePreprocessor` work on `.copy()` of the input. This ensures the original image is never accidentally modified, making the pipeline safe and reversible.

### Why separate Preprocessor and Enhancer?
Separating concerns makes the code modular and easier to explain. Preprocessing normalizes the image (size, color space, orientation). Enhancement applies artistic or analytical transforms.

### Why YCrCb color space for histogram operations?
Applying histogram equalization directly to BGR channels causes color distortion. Converting to YCrCb and equalizing only the Y (luminance) channel preserves the original colors while improving brightness distribution.
