import cv2
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

# Read input image
image_path = r"C:\Users\SANMUGA\OneDrive\Pictures\e4384ab3191e0e9bd55ebb6f2f2aa19e.jpg"
image = cv2.imread(image_path)
if image is None:
    raise FileNotFoundError(f"Image not found at path: {image_path}")

# Convert image into grayscale
gray_image = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

# Create kernel
kernel = np.ones((5, 5), np.uint8)

# Apply dilation
dilated_image = cv2.dilate(gray_image, kernel, iterations=1)

# Save dilated image copy
cv2.imwrite("exp8_output_dilated.jpg", dilated_image)

# Display images using Matplotlib
plt.figure(figsize=(10, 4))

# Original Image
plt.subplot(1, 2, 1)
plt.imshow(gray_image, cmap="gray")
plt.title("Original Image")
plt.axis("off")

# Dilated Image
plt.subplot(1, 2, 2)
plt.imshow(dilated_image, cmap="gray")
plt.title("Dilated Image")
plt.axis("off")

plt.tight_layout()
plt.savefig("exp8_output_dilated.png")
plt.close()

print("Dilation completed. Output saved to exp8_output_dilated.png")