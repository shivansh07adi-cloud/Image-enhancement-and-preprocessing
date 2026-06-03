"""
preprocessor.py
================
Module: Image Preprocessing
Author: Your Name

Description:
    Contains the ImagePreprocessor class which handles common image preprocessing
    operations. Preprocessing is applied before enhancement to normalize or
    transform the image into the required format.

Operations Supported:
    - Grayscale conversion
    - Resize
    - Rotation
    - Flip (horizontal, vertical, both)
    - Fast Non-Local Means Denoising
"""

import cv2
import numpy as np


class ImagePreprocessor:
    """
    A class for performing preprocessing operations on images.

    Preprocessing operations are applied sequentially. Use get_image()
    to retrieve the final preprocessed image.

    Attributes:
        image (np.ndarray): The current state of the image being processed.

    Example:
        >>> preprocessor = ImagePreprocessor(cv_image)
        >>> preprocessor.to_grayscale()
        >>> preprocessor.resize(640, 480)
        >>> result = preprocessor.get_image()
    """

    def __init__(self, image: np.ndarray):
        """
        Initialize with an OpenCV image.

        Args:
            image (np.ndarray): Input image as NumPy array (BGR format).
        """
        self.image = image.copy()

    def get_image(self) -> np.ndarray:
        """
        Retrieve the current (preprocessed) image.

        Returns:
            np.ndarray: The preprocessed image.
        """
        return self.image

    def to_grayscale(self) -> None:
        """
        Convert the image to grayscale.

        If the image is already grayscale (2D array), no operation is performed.
        For color images, uses OpenCV's BGR → Grayscale conversion which applies
        a weighted sum: Y = 0.114*B + 0.587*G + 0.299*R
        """
        if len(self.image.shape) == 3:
            self.image = cv2.cvtColor(self.image, cv2.COLOR_BGR2GRAY)

    def resize(self, width: int, height: int) -> None:
        """
        Resize the image to the specified dimensions.

        Uses INTER_AREA interpolation for shrinking (better quality)
        and INTER_LINEAR for enlarging.

        Args:
            width (int): Target width in pixels.
            height (int): Target height in pixels.
        """
        h, w = self.image.shape[:2]
        interpolation = cv2.INTER_AREA if (width < w or height < h) else cv2.INTER_LINEAR
        self.image = cv2.resize(self.image, (width, height), interpolation=interpolation)

    def rotate(self, angle: float) -> None:
        """
        Rotate the image around its center by the given angle.

        Uses an affine rotation matrix. The image dimensions are preserved —
        parts that rotate outside the frame are cropped.

        Args:
            angle (float): Rotation angle in degrees. Positive = counter-clockwise.
        """
        h, w = self.image.shape[:2]
        center = (w // 2, h // 2)
        M = cv2.getRotationMatrix2D(center, angle, 1.0)
        self.image = cv2.warpAffine(self.image, M, (w, h))

    def flip(self, flip_code: int) -> None:
        """
        Flip the image along the specified axis.

        Args:
            flip_code (int): Flip direction.
                - 1  → Horizontal (left-right mirror)
                - 0  → Vertical (top-bottom mirror)
                - -1 → Both axes (180° rotation equivalent)
        """
        self.image = cv2.flip(self.image, flip_code)

    def fast_denoise(self) -> None:
        """
        Apply Fast Non-Local Means Denoising.

        This algorithm compares patches across the image to find similar regions
        and averages them, producing high-quality noise reduction while
        preserving fine details and textures.

        Works on both grayscale and color images automatically.
        """
        if len(self.image.shape) == 2:
            self.image = cv2.fastNlMeansDenoising(self.image, h=10)
        else:
            self.image = cv2.fastNlMeansDenoisingColored(self.image, h=10, hColor=10)
