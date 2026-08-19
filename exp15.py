import cv2
import numpy as np

# Read the input image
image_path = "C:\Users\SANMUGA\OneDrive\Pictures\e4384ab3191e0e9bd55ebb6f2f2aa19e.jpg"
image = cv2.imread(image_path)
if image is None:
    raise FileNotFoundError(f"Image not found: {image_path}")

# Convert the image to grayscale
gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
# Convert to float32 for Harris Corner Detection
gray = np.float32(gray)
# Apply Harris Corner Detection
harris_corners = cv2.cornerHarris(gray, blockSize=2, ksize=3, k=0.04)
# Dilate corner points for better visibility
harris_corners = cv2.dilate(harris_corners, None)
# Mark detected corners in red
image[harris_corners > 0.01 * harris_corners.max()] = [0, 0, 255]
# Save the result
output_path = "output_harris_corners.png"
cv2.imwrite(output_path, image)
print(f"Saved {output_path}")