# 1. Start the program.

# 2. Import OpenCV and NumPy libraries.
import cv2
import numpy as np

# 3. Read the original image.
image_path = r"C:\Users\SANMUGA\OneDrive\Pictures\e4384ab3191e0e9bd55ebb6f2f2aa19e.jpg"
image = cv2.imread(image_path)

if image is None:
    raise FileNotFoundError(f"Image not found at path: {image_path}")

# 4. Create a text watermark.
watermark_text = "Sanmuga Priyan S"
font = cv2.FONT_HERSHEY_SIMPLEX
font_scale = 1.5
color = (0, 255, 255)  # Yellow color text
thickness = 3

# Create an overlay for blending
overlay = image.copy()
height, width = image.shape[:2]
position = (int(width * 0.1), int(height * 0.5))

# 5. Place the watermark on the image.
cv2.putText(overlay, watermark_text, position, font, font_scale, color, thickness)

# 6. Blend the watermark with the original image.
alpha = 0.6
watermarked_image = cv2.addWeighted(overlay, alpha, image, 1 - alpha, 0)

# Save the watermarked image
cv2.imwrite("exp17_output_watermarked.jpg", watermarked_image)

# 7. Display the watermarked image.
cv2.imshow("Original Image", image)
cv2.imshow("Watermarked Image", watermarked_image)
cv2.waitKey(2000)
cv2.destroyAllWindows()

# 8. Stop the program.
