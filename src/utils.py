"""
utils.py
=========
Module: Utility Functions
Author: Your Name

Description:
    Helper functions for image format conversion and metadata extraction.
    These utilities bridge between PIL (used by Streamlit) and OpenCV
    (used for processing), and provide image statistics.
"""

import cv2
import numpy as np
from PIL import Image


def pil_to_cv2(pil_image: Image.Image) -> np.ndarray:
    """
    Convert a PIL Image to an OpenCV-compatible NumPy array.

    PIL uses RGB channel order; OpenCV uses BGR. This function handles
    the conversion including alpha channel (RGBA) images.

    Args:
        pil_image (Image.Image): Input PIL image.

    Returns:
        np.ndarray: Image as BGR NumPy array suitable for OpenCV.
    """
    img_array = np.array(pil_image)

    if len(img_array.shape) == 2:
        # Already grayscale
        return img_array
    elif img_array.shape[2] == 4:
        # RGBA → BGR (drop alpha)
        return cv2.cvtColor(img_array, cv2.COLOR_RGBA2BGR)
    else:
        # RGB → BGR
        return cv2.cvtColor(img_array, cv2.COLOR_RGB2BGR)


def cv2_to_pil(cv_image: np.ndarray) -> Image.Image:
    """
    Convert an OpenCV NumPy array to a PIL Image.

    Handles both grayscale and BGR color images.

    Args:
        cv_image (np.ndarray): OpenCV image (BGR or grayscale).

    Returns:
        Image.Image: PIL Image in RGB or grayscale mode.
    """
    if len(cv_image.shape) == 2:
        # Grayscale
        return Image.fromarray(cv_image)
    else:
        # BGR → RGB
        rgb = cv2.cvtColor(cv_image, cv2.COLOR_BGR2RGB)
        return Image.fromarray(rgb)


def get_image_info(image: np.ndarray) -> dict:
    """
    Extract basic metadata and statistics from an image.

    Args:
        image (np.ndarray): Input image (BGR or grayscale).

    Returns:
        dict: Dictionary containing:
            - width (int): Image width in pixels
            - height (int): Image height in pixels
            - channels (int or str): Number of color channels
            - mean (float): Mean pixel value (0-255)
            - std (float): Standard deviation of pixel values
            - min (int): Minimum pixel value
            - max (int): Maximum pixel value
    """
    h, w = image.shape[:2]
    channels = image.shape[2] if len(image.shape) == 3 else "1 (Gray)"

    return {
        "width": w,
        "height": h,
        "channels": channels,
        "mean": float(np.mean(image)),
        "std": float(np.std(image)),
        "min": int(np.min(image)),
        "max": int(np.max(image)),
    }
