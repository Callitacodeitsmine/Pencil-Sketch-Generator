from pathlib import Path
import cv2


def create_pencil_sketch(
    input_image_path: str,
    output_image_path: str = "pencil_sketch.png",
    blur_kernel_size: tuple[int, int] = (21, 21),
    scale: float = 256.0,
) -> None:
    """Convert an image into a pencil sketch using grayscale, inversion, Gaussian blur, and dodge division."""
    source_file = Path(input_image_path)
    if not source_file.exists():
        raise FileNotFoundError(
            f"Input image '{source_file}' was not found. "
            "Update 'INPUT_IMAGE_PATH' with the name or path of your image file (e.g., 'your_image.jpg')."
        )

    image = cv2.imread(str(source_file))
    if image is None:
        raise ValueError(
            f"Could not read image '{source_file}'. "
            "Provide a valid image file such as .jpg, .jpeg, or .png."
        )

    k_w, k_h = blur_kernel_size
    if k_w % 2 == 0 or k_h % 2 == 0 or k_w <= 0 or k_h <= 0:
        raise ValueError("blur_kernel_size must contain positive odd integers, such as (21, 21).")

    # Step 1: Convert BGR image to single-channel grayscale
    gray_img = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

    # Step 2: Invert the grayscale image
    inverted_img = cv2.bitwise_not(gray_img)

    # Step 3: Apply Gaussian blur to the inverted image
    blurred_img = cv2.GaussianBlur(inverted_img, blur_kernel_size, 0)

    # Step 4: Invert the blurred image and apply color-dodge division
    inverted_blur = cv2.bitwise_not(blurred_img)
    sketch = cv2.divide(gray_img, inverted_blur, scale=scale)

    out_file = Path(output_image_path)
    out_file.parent.mkdir(parents=True, exist_ok=True)
    cv2.imwrite(str(out_file), sketch)
    print(f"Saved pencil sketch to '{out_file}'.")


if __name__ == "__main__":
    # Replace "your_image.jpg" with the actual file name or path of your target image.
    INPUT_IMAGE_PATH = "your_image.jpg"
    OUTPUT_IMAGE_PATH = "pencil_sketch.png"

    create_pencil_sketch(
        input_image_path=INPUT_IMAGE_PATH,
        output_image_path=OUTPUT_IMAGE_PATH,
        blur_kernel_size=(21, 21),
        scale=256.0,
    )
