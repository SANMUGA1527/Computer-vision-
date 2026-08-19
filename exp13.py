import cv2
import numpy as np

image_path = "C:\Users\SANMUGA\OneDrive\Pictures\e4384ab3191e0e9bd55ebb6f2f2aa19e.jpg"
image = cv2.imread(image_path)
if image is None:
    raise FileNotFoundError(f"Image not found: {image_path}")

rows, cols, ch = image.shape
pts1 = np.float32([[50, 50], [200, 50], [50, 200]])
pts2 = np.float32([[10, 100], [200, 50], [100, 250]])
matrix = cv2.getAffineTransform(pts1, pts2)
transformed_image = cv2.warpAffine(image, matrix, (cols, rows))
cv2.imwrite("output_affine_transformed.png", transformed_image)
print("Saved output_affine_transformed.png")