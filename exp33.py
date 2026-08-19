import cv2
import numpy as np

def create_rectangle_image(width=600, height=400):
    """
    Creates a white image of size (height x width x 3) and draws a rectangle shape using OpenCV.
    """
    # 1. Create a white canvas (height x width x 3)
    image = np.ones((height, width, 3), dtype=np.uint8) * 255

    # 2. Define rectangle corner coordinates (centered)
    pt1 = (width // 4, height // 4)
    pt2 = (3 * width // 4, 3 * height // 4)

    # 3. Draw Rectangle shape using cv2.rectangle (Color: Red, Thickness: 3px)
    color = (0, 0, 255)  # BGR format for Red
    thickness = 3
    cv2.rectangle(image, pt1, pt2, color, thickness)

    # 4. Save output image
    output_path = "exp33_output_rectangle.png"
    cv2.imwrite(output_path, image)
    print(f"White canvas created ({width}x{height}) with rectangle!")
    print(f"Rectangle Top-Left: {pt1}, Bottom-Right: {pt2}")
    print(f"Saved result to: {output_path}")

    # 5. Display image with GUI fallback
    try:
        cv2.imshow("Rectangle Shape Image", image)
        cv2.waitKey(2000)
        cv2.destroyAllWindows()
    except Exception:
        print("GUI window display skipped; output saved to disk.")

    return image

if __name__ == "__main__":
    # Prompt for dimensions or use defaults
    try:
        w_in = input("Enter image width (default 600): ").strip()
        h_in = input("Enter image height (default 400): ").strip()
        w = int(w_in) if w_in else 600
        h = int(h_in) if h_in else 400
    except (ValueError, EOFError):
        w, h = 600, 400

    create_rectangle_image(width=w, height=h)
