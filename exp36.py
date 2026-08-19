import cv2
import numpy as np
import os

def subtract_background_by_color(image_path, output_path="exp36_output_bg_subtracted.jpg"):
    """
    Subtracts background from an input image based on HSV color levels using OpenCV.
    """
    # 1. Read input image
    image = cv2.imread(image_path)
    if image is None:
        raise FileNotFoundError(f"Image not found at path: {image_path}")

    # 2. Convert image to HSV color space for accurate color segmentation
    hsv = cv2.cvtColor(image, cv2.COLOR_BGR2HSV)

    # 3. Define color levels for background subtraction
    # Example: Define HSV range for dark / neutral background levels
    lower_bg = np.array([0, 0, 0], dtype=np.uint8)
    upper_bg = np.array([180, 100, 130], dtype=np.uint8)

    # Create background mask
    bg_mask = cv2.inRange(hsv, lower_bg, upper_bg)

    # Invert mask to select foreground objects
    fg_mask = cv2.bitwise_not(bg_mask)

    # Apply morphological operation to clean noise
    kernel = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (5, 5))
    fg_mask_cleaned = cv2.morphologyEx(fg_mask, cv2.MORPH_OPEN, kernel)
    fg_mask_cleaned = cv2.morphologyEx(fg_mask_cleaned, cv2.MORPH_CLOSE, kernel)

    # 4. Extract Foreground (Subtract Background)
    foreground = cv2.bitwise_and(image, image, mask=fg_mask_cleaned)

    # Create a clean white background replacement image
    white_bg = np.ones_like(image) * 255
    background_replaced = np.where(fg_mask_cleaned[:, :, None] == 255, image, white_bg)

    print("Background subtraction based on color levels completed successfully!")

    # 5. Save output images
    cv2.imwrite(output_path, foreground)
    cv2.imwrite("exp36_output_white_bg.jpg", background_replaced)
    print(f"Saved background subtracted image to: {output_path}")
    print("Saved white background replacement to: exp36_output_white_bg.jpg")

    # 6. Display images with GUI fallback
    try:
        cv2.imshow("Original Image", image)
        cv2.imshow("Foreground (Background Subtracted)", foreground)
        cv2.imshow("White Background Replacement", background_replaced)
        cv2.waitKey(2000)
        cv2.destroyAllWindows()
    except Exception:
        print("GUI window display skipped; output saved to disk.")

    return foreground

if __name__ == "__main__":
    image_path = r"C:\Users\SANMUGA\OneDrive\Pictures\e4384ab3191e0e9bd55ebb6f2f2aa19e.jpg"
    if not os.path.exists(image_path):
        image_path = r"C:\Users\SANMUGA\OneDrive\Pictures\1776051040397.jpg"

    subtract_background_by_color(image_path)
