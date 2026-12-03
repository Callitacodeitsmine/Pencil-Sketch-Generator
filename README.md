# Pencil Sketch Generator

A Python script using **OpenCV** that transforms a standard photo into a pencil-sketch style image by combining grayscale conversion, image inversion, Gaussian blur, and dodge division.

## Features
- **Pencil Sketch Effect:** Converts an input image to grayscale, inverts it, applies Gaussian smoothing, and divides the grayscale image by the inverted blur (`cv2.divide`).
- **Configurable Input & Output:** Set `INPUT_IMAGE_PATH` for your source image and `OUTPUT_IMAGE_PATH` for the saved sketch.
- **Input Validation:** Checks that the source image exists and decodes properly, and verifies odd positive blur kernel dimensions.
## Result

<div align="center">
<img src="Result/input.jpg" width="175">
  <img src="Result/input_blurred.jpg" width="175">
  <img src="Result/input_gray.jpg" width="175">
  <img src="Result/input_inverted.jpg" width="175">
  <img src="Result/input_sketch.jpg" width="175">
</div>

## Prerequisites
- **Python 3.8+**
- **OpenCV (`opencv-python`)**:
  ```bash
  pip install opencv-python
