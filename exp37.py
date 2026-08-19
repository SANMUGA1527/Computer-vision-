import cv2
import numpy as np
import os

def subtract_foreground_by_color(image_path, output_path="exp37_output_fg_subtracted.jpg"):
    """
    Subtracts the foreground of an input image based on color levels using OpenCV,
    leaving only the background regions.
    """
    # 1. Read input image
    image = cv2.imread(image_path)
    if image is None:
        raise FileNotFoundError(f"Image not found at path: {image_path}")

    # 2. Convert image to HSV color space for accurate color segmentation
    hsv = cv2.cvtColor(image, cv2.COLOR_BGR2HSV)

    # 3. Define color levels for foreground objects
    # Example: Define HSV range for prominent foreground color levels
    lower_fg = np.array([0, 50, 50], dtype=np.uint8)
    upper_fg = np.array([180, 255, 255], dtype=np.uint8)

    # Create foreground mask based on color levels
    fg_mask = cv2.inRange(hsv, lower_fg, upper_fg)

    # 4. Subtract Foreground (Invert mask to retain background only)
    bg_mask = cv2.bitwise_not(fg_mask)

    # Apply morphological operation to clean mask edges
    kernel = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (5, 5))
    bg_mask_cleaned = cv2.morphologyEx(bg_mask, cv2.MORPH_OPEN, kernel)

    # Extract background (Foreground Subtracted)
    background_only = cv2.bitwise_and(image, image, mask=bg_mask_cleaned)

    print("Foreground subtraction based on color levels completed successfully!")

    # 5. Save output image
    cv2.imwrite(output_path, background_only)
    print(f"Saved foreground subtracted image to: {output_path}")

    # 6. Display images with GUI fallback
    try:
        cv2.imshow("Original Image", image)
        cv2.imshow("Foreground Mask", fg_mask)
        cv2.imshow("Background Only (Foreground Subtracted)", background_only)
        cv2.waitKey(2000)
        cv2.destroyAllWindows()
    except Exception:
        print("GUI window display skipped; output saved to disk.")

    return background_only

if __name__ == "__main__":
    image_path = r"C:\Users\SANMUGA\OneDrive\Pictures\e4384ab3191e0e9bd55ebb6f2f2aa19e.jpg"
    if not os.path.exists(image_path):
        image_path = r"C:\Users\SANMUGA\OneDrive\Pictures\1776051040397.jpg"

    subtract_foreground_by_color(image_path)
