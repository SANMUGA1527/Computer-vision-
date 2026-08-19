import cv2
import numpy as np

# Read image
image_path = r"C:\Users\SANMUGA\OneDrive\Pictures\e4384ab3191e0e9bd55ebb6f2f2aa19e.jpg"
image = cv2.imread(image_path)
if image is None:
    raise FileNotFoundError(f"Image not found: {image_path}")

rows, cols, ch = image.shape
pts1 = np.float32([[50, 50], [400, 50], [50, 400], [400, 400]])
pts2 = np.float32([[10, 100], [300, 50], [100, 300], [350, 350]])

# Perspective Transformation Matrix
matrix = cv2.getPerspectiveTransform(pts1, pts2)
transformed_image = cv2.warpPerspective(image, matrix, (cols, rows))

# Save output image with experiment 14 prefix
output_path = "exp14_output_perspective_transformed.png"
cv2.imwrite(output_path, transformed_image)
print(f"Saved {output_path}")