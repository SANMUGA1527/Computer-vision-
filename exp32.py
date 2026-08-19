import cv2
import numpy as np

def create_corner_boxes_image(width=600, height=400):
    """
    Creates a white image of size (height x width x 3) and places 4 boxes 
    of Black, Blue, Green, and Red at each corner.
    Each box is 1/10th the height and width of the canvas.
    """
    # 1. Create a 3D NumPy array of ones scaled by 255 for a white canvas
    image = np.ones((height, width, 3), dtype=np.uint8) * 255

    # 2. Calculate box dimensions (1/10th size of the image)
    box_h = max(1, height // 10)
    box_w = max(1, width // 10)

    # 3. Fill 4 corner boxes:
    # Top-Left Corner: Black [0, 0, 0]
    image[0:box_h, 0:box_w] = [0, 0, 0]

    # Top-Right Corner: Blue [255, 0, 0] (BGR format)
    image[0:box_h, width - box_w:width] = [255, 0, 0]

    # Bottom-Left Corner: Green [0, 255, 0] (BGR format)
    image[height - box_h:height, 0:box_w] = [0, 255, 0]

    # Bottom-Right Corner: Red [0, 0, 255] (BGR format)
    image[height - box_h:height, width - box_w:width] = [0, 0, 255]

    # 4. Save the generated image
    output_path = "exp32_output_corner_boxes.png"
    cv2.imwrite(output_path, image)
    print(f"Image created successfully ({width}x{height})!")
    print(f"Box size: {box_w}x{box_h} pixels (1/10th scale)")
    print(f"Saved result to: {output_path}")

    # 5. Display image with GUI fallback
    try:
        cv2.imshow("Corner Color Boxes Image", image)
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

    create_corner_boxes_image(width=w, height=h)
