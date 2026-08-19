import cv2
import os

def add_text_to_image(image_path, text_string="Sanmuga Priyan S", output_path="exp35_output_text.jpg"):
    """
    Reads an input image and overlays a user-specified text string using OpenCV.
    """
    # 1. Read input image
    image = cv2.imread(image_path)
    if image is None:
        raise FileNotFoundError(f"Image not found at path: {image_path}")

    output_image = image.copy()
    height, width = image.shape[:2]

    # 2. Text parameters
    font = cv2.FONT_HERSHEY_SIMPLEX
    font_scale = max(0.8, min(width, height) / 500.0)
    color = (0, 255, 255)  # Yellow text (BGR)
    thickness = 3
    position = (int(width * 0.1), int(height * 0.2))  # Positioned at 10% width, 20% height

    # Add background rectangle for high text legibility
    (text_w, text_h), baseline = cv2.getTextSize(text_string, font, font_scale, thickness)
    bg_pt1 = (position[0] - 10, position[1] - text_h - 10)
    bg_pt2 = (position[0] + text_w + 10, position[1] + baseline + 10)
    cv2.rectangle(output_image, bg_pt1, bg_pt2, (0, 0, 0), -1)

    # 3. Draw text string onto the image using cv2.putText
    cv2.putText(output_image, text_string, position, font, font_scale, color, thickness, cv2.LINE_AA)

    # 4. Save output image
    cv2.imwrite(output_path, output_image)
    print(f"Text overlay completed: '{text_string}'")
    print(f"Saved result to: {output_path}")

    # 5. Display image with GUI fallback
    try:
        cv2.imshow("Original Image", image)
        cv2.imshow("Image with Custom Text", output_image)
        cv2.waitKey(2000)
        cv2.destroyAllWindows()
    except Exception:
        print("GUI window display skipped; output saved to disk.")

    return output_image

if __name__ == "__main__":
    image_path = r"C:\Users\SANMUGA\OneDrive\Pictures\1776051040397.jpg"
    if not os.path.exists(image_path):
        image_path = r"C:\Users\SANMUGA\OneDrive\Pictures\e4384ab3191e0e9bd55ebb6f2f2aa19e.jpg"

    # Prompt user for text input or use default
    try:
        user_text = input("Enter text string to add to the image (default 'Computer Vision Lab'): ").strip()
        if not user_text:
            user_text = "Computer Vision Lab"
    except (ValueError, EOFError):
        user_text = "Computer Vision Lab"

    add_text_to_image(image_path, text_string=user_text)
