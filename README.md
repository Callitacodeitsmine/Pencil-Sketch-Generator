# Pencil Sketch Generator

A Python script using **OpenCV** that transforms a standard photo into a pencil-sketch style image by combining grayscale conversion, image inversion, Gaussian blur, and dodge division.

## Features
- **Pencil Sketch Effect:** Converts an input image to grayscale, inverts it, applies Gaussian smoothing, and divides the grayscale image by the inverted blur (`cv2.divide`).
- **Configurable Input & Output:** Set `INPUT_IMAGE_PATH` for your source image and `OUTPUT_IMAGE_PATH` for the saved sketch.
- **Input Validation:** Checks that the source image exists and decodes properly, and verifies odd positive blur kernel dimensions.

## Prerequisites
- **Python 3.8+**
- **OpenCV (`opencv-python`)**:
  ```bash
  pip install opencv-python
