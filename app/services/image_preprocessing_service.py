import cv2
import numpy as np


class ImagePreprocessingService:

    @staticmethod
    def preprocess(image_path: str):

        # Read image
        image = cv2.imread(image_path)

        # Convert to grayscale
        gray = cv2.cvtColor(
            image,
            cv2.COLOR_BGR2GRAY
        )

        # Remove noise
        denoise = cv2.fastNlMeansDenoising(
            gray
        )

        # Increase contrast
        thresh = cv2.adaptiveThreshold(

            denoise,

            255,

            cv2.ADAPTIVE_THRESH_GAUSSIAN_C,

            cv2.THRESH_BINARY,

            31,

            11

        )

        # Slight sharpening
        kernel = np.array([
            [0, -1, 0],
            [-1, 5, -1],
            [0, -1, 0]
        ])

        sharpen = cv2.filter2D(
            thresh,
            -1,
            kernel
        )

        return sharpen