import cv2
import numpy as np

# Read the input image
image_path = r"C:\Users\SANMUGA\OneDrive\Pictures\e4384ab3191e0e9bd55ebb6f2f2aa19e.jpg"
image = cv2.imread(image_path)
if image is None:
    raise FileNotFoundError(f"Image not found: {image_path}")

# Convert the image to grayscale
gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
# Apply Sobel filter in X and Y directions
sobel_x = cv2.Sobel(gray, cv2.CV_64F, 1, 0, ksize=3) # Gradient in X direction
sobel_y = cv2.Sobel(gray, cv2.CV_64F, 0, 1, ksize=3) # Gradient in Y direction
# Convert gradients to absolute scale
sobel_x = cv2.convertScaleAbs(sobel_x)
sobel_y = cv2.convertScaleAbs(sobel_y)
# Combine the gradients
sobel_combined = cv2.addWeighted(sobel_x, 0.5, sobel_y, 0.5, 0)

# Save the results with exp16 prefix
cv2.imwrite("exp16_output_sobel_x.png", sobel_x)
cv2.imwrite("exp16_output_sobel_y.png", sobel_y)
cv2.imwrite("exp16_output_sobel_combined.png", sobel_combined)
print("Saved exp16_output_sobel_x.png, exp16_output_sobel_y.png, and exp16_output_sobel_combined.png")