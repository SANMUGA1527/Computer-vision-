import cv2
import numpy as np
import os

def segment_image_thresholding(image_path, thresh_val=127, max_val=255):
    # 1. Read input image in grayscale
    image = cv2.imread(image_path)
    if image is None:
        raise FileNotFoundError(f"Image not found at path: {image_path}")

    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

    # 2. Binary Thresholding Segmentation (T = thresh_val)
    _, binary_segmented = cv2.threshold(gray, thresh_val, max_val, cv2.THRESH_BINARY)

    # 3. Binary Inverted Thresholding Segmentation
    _, binary_inv_segmented = cv2.threshold(gray, thresh_val, max_val, cv2.THRESH_BINARY_INV)

    # 4. Otsu's Automatic Threshold Segmentation
    _, otsu_segmented = cv2.threshold(gray, 0, max_val, cv2.THRESH_BINARY + cv2.THRESH_OTSU)

    # 5. Multi-level Thresholding / Color Segmentation Mask
    # Segment foreground regions based on intensity range [100, 200]
    segmented_mask = cv2.inRange(gray, 100, 200)
    color_segmented = cv2.bitwise_and(image, image, mask=segmented_mask)

    print(f"Segmentation completed with threshold value T = {thresh_val}")

    # 6. Save segmented output images
    cv2.imwrite("exp31_output_binary_segmented.jpg", binary_segmented)
    cv2.imwrite("exp31_output_otsu_segmented.jpg", otsu_segmented)
    cv2.imwrite("exp31_output_color_segmented.jpg", color_segmented)

    print("Saved exp31_output_binary_segmented.jpg, exp31_output_otsu_segmented.jpg, and exp31_output_color_segmented.jpg")

    # 7. Display images with GUI fallback
    try:
        cv2.imshow("Original Image", image)
        cv2.imshow("Binary Threshold Segmented", binary_segmented)
        cv2.imshow("Otsu Segmented", otsu_segmented)
        cv2.imshow("Color Mask Segmented", color_segmented)
        cv2.waitKey(2000)
        cv2.destroyAllWindows()
    except Exception:
        print("GUI window display skipped; output saved to disk.")

if __name__ == "__main__":
    image_path = r"C:\Users\SANMUGA\OneDrive\Pictures\e4384ab3191e0e9bd55ebb6f2f2aa19e.jpg"
    if not os.path.exists(image_path):
        image_path = r"C:\Users\SANMUGA\OneDrive\Pictures\1776051040397.jpg"

    segment_image_thresholding(image_path, thresh_val=127)
