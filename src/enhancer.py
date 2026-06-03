"""
enhancer.py
============
Module: Image Enhancement
Author: Your Name

Description:
    Contains the ImageEnhancer class which provides various image enhancement
    techniques using OpenCV. Each method takes a copy of the stored image,
    applies the transformation, and returns the result without modifying the
    original image.

Techniques Supported:
    - Brightness & Contrast adjustment
    - Histogram Equalization
    - CLAHE (Contrast Limited Adaptive Histogram Equalization)
    - Gamma Correction
    - Sharpening
    - Gaussian Blur (Noise Reduction)
    - Median Blur (Noise Reduction)
    - Bilateral Filter
    - Canny Edge Detection
    - Emboss Effect
    - Pencil Sketch
    - HDR Effect
"""

import cv2
import numpy as np


class ImageEnhancer:
    """
    A class for applying various image enhancement techniques.

    Attributes:
        image (np.ndarray): The input image in BGR or grayscale format.

    Example:
        >>> enhancer = ImageEnhancer(cv_image)
        >>> result = enhancer.brightness_contrast(brightness=30, contrast=1.5)
    """

    def __init__(self, image: np.ndarray):
        """
        Initialize the ImageEnhancer with an OpenCV image.

        Args:
            image (np.ndarray): Input image as a NumPy array (BGR or grayscale).
        """
        self.image = image.copy()

    # ─── Brightness & Contrast ──────────────────────────────────────────────────
    def brightness_contrast(self, brightness: int = 0, contrast: float = 1.0) -> np.ndarray:
        """
        Adjust the brightness and contrast of the image.

        Uses the formula: output = contrast * input + brightness
        Values are clipped to the valid [0, 255] range.

        Args:
            brightness (int): Brightness offset. Positive = brighter, negative = darker.
                              Range: -100 to 100.
            contrast (float): Contrast multiplier. > 1 increases contrast, < 1 decreases.
                               Range: 0.1 to 3.0.

        Returns:
            np.ndarray: Enhanced image.
        """
        result = cv2.convertScaleAbs(self.image, alpha=contrast, beta=brightness)
        return result

    # ─── Histogram Equalization ─────────────────────────────────────────────────
    def histogram_equalization(self) -> np.ndarray:
        """
        Apply global histogram equalization to improve image contrast.

        For color images, converts to YCrCb color space, equalizes only the
        luminance (Y) channel, then converts back to BGR. This prevents
        color distortion.

        Returns:
            np.ndarray: Contrast-enhanced image.
        """
        if len(self.image.shape) == 2:
            # Grayscale
            return cv2.equalizeHist(self.image)
        else:
            # Color: equalize only the Y (luminance) channel
            ycrcb = cv2.cvtColor(self.image, cv2.COLOR_BGR2YCrCb)
            ycrcb[:, :, 0] = cv2.equalizeHist(ycrcb[:, :, 0])
            return cv2.cvtColor(ycrcb, cv2.COLOR_YCrCb2BGR)

    # ─── CLAHE ──────────────────────────────────────────────────────────────────
    def clahe(self, clip_limit: float = 2.0, tile_size: int = 8) -> np.ndarray:
        """
        Apply CLAHE (Contrast Limited Adaptive Histogram Equalization).

        Unlike global histogram equalization, CLAHE operates on small regions
        (tiles) of the image and limits contrast amplification using a clip limit.
        This is more effective for images with varying lighting conditions.

        Args:
            clip_limit (float): Threshold for contrast limiting. Higher = more contrast.
            tile_size (int): Size of grid for histogram equalization (NxN tiles).

        Returns:
            np.ndarray: CLAHE-enhanced image.
        """
        clahe_obj = cv2.createCLAHE(clipLimit=clip_limit, tileGridSize=(tile_size, tile_size))
        if len(self.image.shape) == 2:
            return clahe_obj.apply(self.image)
        else:
            ycrcb = cv2.cvtColor(self.image, cv2.COLOR_BGR2YCrCb)
            ycrcb[:, :, 0] = clahe_obj.apply(ycrcb[:, :, 0])
            return cv2.cvtColor(ycrcb, cv2.COLOR_YCrCb2BGR)

    # ─── Gamma Correction ───────────────────────────────────────────────────────
    def gamma_correction(self, gamma: float = 1.0) -> np.ndarray:
        """
        Apply gamma correction to adjust image brightness non-linearly.

        Uses the formula: output = (input / 255) ^ (1/gamma) * 255
        A lookup table (LUT) is used for efficiency.

        Args:
            gamma (float): Gamma value. < 1 brightens the image, > 1 darkens it.

        Returns:
            np.ndarray: Gamma-corrected image.
        """
        inv_gamma = 1.0 / gamma
        table = np.array([
            ((i / 255.0) ** inv_gamma) * 255
            for i in np.arange(256)
        ]).astype("uint8")
        return cv2.LUT(self.image, table)

    # ─── Sharpening ─────────────────────────────────────────────────────────────
    def sharpen(self, intensity: int = 2) -> np.ndarray:
        """
        Sharpen the image using an unsharp masking technique.

        Subtracts a blurred version from the original to extract high-frequency
        details, then adds them back amplified.

        Args:
            intensity (int): Sharpening strength multiplier (1-5).

        Returns:
            np.ndarray: Sharpened image.
        """
        blurred = cv2.GaussianBlur(self.image, (0, 0), 3)
        sharpened = cv2.addWeighted(self.image, 1 + intensity, blurred, -intensity, 0)
        return sharpened

    # ─── Gaussian Blur ──────────────────────────────────────────────────────────
    def gaussian_blur(self, kernel_size: int = 5, sigma: float = 1.0) -> np.ndarray:
        """
        Apply Gaussian blur for noise reduction.

        Convolves the image with a Gaussian kernel. Larger kernels and sigma
        values produce more smoothing/blurring.

        Args:
            kernel_size (int): Size of the Gaussian kernel (must be odd).
            sigma (float): Standard deviation of the Gaussian distribution.

        Returns:
            np.ndarray: Blurred image.
        """
        if kernel_size % 2 == 0:
            kernel_size += 1
        return cv2.GaussianBlur(self.image, (kernel_size, kernel_size), sigma)

    # ─── Median Blur ────────────────────────────────────────────────────────────
    def median_blur(self, kernel_size: int = 5) -> np.ndarray:
        """
        Apply median blur — especially effective for salt-and-pepper noise.

        Replaces each pixel with the median of its neighbors. Unlike Gaussian
        blur, it preserves edges better while removing impulse noise.

        Args:
            kernel_size (int): Size of the kernel (must be odd and > 1).

        Returns:
            np.ndarray: Denoised image.
        """
        if kernel_size % 2 == 0:
            kernel_size += 1
        return cv2.medianBlur(self.image, kernel_size)

    # ─── Bilateral Filter ───────────────────────────────────────────────────────
    def bilateral_filter(self, d: int = 9, sigma_color: float = 75, sigma_space: float = 75) -> np.ndarray:
        """
        Apply bilateral filter — edge-preserving smoothing.

        Unlike Gaussian blur, bilateral filter considers both spatial distance
        AND intensity difference, preserving edges while smoothing flat regions.

        Args:
            d (int): Diameter of each pixel neighborhood.
            sigma_color (float): Filter sigma in color space. Larger = wider color mixing.
            sigma_space (float): Filter sigma in coordinate space. Larger = farther pixels influence.

        Returns:
            np.ndarray: Filtered image with edges preserved.
        """
        return cv2.bilateralFilter(self.image, d, sigma_color, sigma_space)

    # ─── Canny Edge Detection ───────────────────────────────────────────────────
    def canny_edge(self, threshold1: int = 50, threshold2: int = 150) -> np.ndarray:
        """
        Detect edges using the Canny edge detection algorithm.

        Steps: Gaussian smoothing → Gradient computation → Non-maximum suppression
               → Double thresholding → Edge tracking by hysteresis.

        Args:
            threshold1 (int): Lower threshold for the hysteresis procedure.
            threshold2 (int): Upper threshold for the hysteresis procedure.

        Returns:
            np.ndarray: Binary edge map (grayscale).
        """
        gray = cv2.cvtColor(self.image, cv2.COLOR_BGR2GRAY) if len(self.image.shape) == 3 else self.image
        edges = cv2.Canny(gray, threshold1, threshold2)
        return edges

    # ─── Emboss Effect ──────────────────────────────────────────────────────────
    def emboss(self) -> np.ndarray:
        """
        Apply an emboss effect to create a 3D raised appearance.

        Uses a fixed emboss kernel that highlights edges diagonally,
        then shifts pixel values to center around 128 (mid-gray).

        Returns:
            np.ndarray: Embossed image in grayscale.
        """
        kernel = np.array([
            [-2, -1,  0],
            [-1,  1,  1],
            [ 0,  1,  2]
        ])
        gray = cv2.cvtColor(self.image, cv2.COLOR_BGR2GRAY) if len(self.image.shape) == 3 else self.image
        embossed = cv2.filter2D(gray, -1, kernel) + 128
        return np.clip(embossed, 0, 255).astype(np.uint8)

    # ─── Pencil Sketch ──────────────────────────────────────────────────────────
    def pencil_sketch(self) -> np.ndarray:
        """
        Convert the image to a pencil sketch effect.

        Uses OpenCV's built-in pencilSketch function which applies an
        edge-preserving filter and normalizes the result.

        Returns:
            np.ndarray: Grayscale pencil sketch of the image.
        """
        gray_sketch, _ = cv2.pencilSketch(self.image, sigma_s=60, sigma_r=0.07, shade_factor=0.05)
        return gray_sketch

    # ─── HDR Effect ─────────────────────────────────────────────────────────────
    def hdr_effect(self) -> np.ndarray:
        """
        Apply an HDR (High Dynamic Range) look to the image.

        Uses OpenCV's detailEnhance function to boost local contrast and
        fine details, mimicking the look of HDR-processed photos.

        Returns:
            np.ndarray: HDR-styled image.
        """
        return cv2.detailEnhance(self.image, sigma_s=12, sigma_r=0.15)
