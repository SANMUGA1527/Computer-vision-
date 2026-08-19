import cv2
import numpy as np

def create_circle_image(width=600, height=400):
    """
    Creates a white image of size (height x width x 3) and draws a circle shape using OpenCV.
    """
    # 1. Create a white canvas (height x width x 3)
    image = np.ones((height, width, 3), dtype=np.uint8) * 255

    # 2. Define circle parameters (centered)
    center = (width // 2, height // 2)
    radius = min(width, height) // 4

    # 3. Draw Circle shape using cv2.circle (Color: Blue, Thickness: 3px)
    color = (255, 0, 0)  # BGR format for Blue
    thickness = 3
    cv2.circle(image, center, radius, color, thickness)

    # 4. Save output image
    output_path = "exp34_output_circle.png"
    cv2.imwrite(output_path, image)
    print(f"White canvas created ({width}x{height}) with circle!")
    print(f"Circle Center: {center}, Radius: {radius} pixels")
    print(f"Saved result to: {output_path}")

    # 5. Display image with GUI fallback
    try:
        cv2.imshow("Circle Shape Image", image)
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

    create_circle_image(width=w, height=h)
