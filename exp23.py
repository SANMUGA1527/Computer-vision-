# 1. Start the program.

# 2. Import OpenCV and NumPy libraries.
import cv2
import numpy as np

# 3. Read the input image.
image_path = r"C:\Users\SANMUGA\OneDrive\Pictures\e4384ab3191e0e9bd55ebb6f2f2aa19e.jpg"
image = cv2.imread(image_path)

if image is None:
    raise FileNotFoundError(f"Image not found at path: {image_path}")

# 4. Convert image into grayscale.
gray_image = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

# 5. Create a structuring element.
kernel = np.ones((9, 9), np.uint8)

# 6. Apply Top Hat morphological operation.
top_hat_image = cv2.morphologyEx(gray_image, cv2.MORPH_TOPHAT, kernel)

# Save output image
cv2.imwrite("exp23_output_top_hat.jpg", top_hat_image)

# 7. Display original and processed images.
cv2.imshow("Original Image", image)
cv2.imshow("Top Hat Image", top_hat_image)
cv2.waitKey(2000)
cv2.destroyAllWindows()

# 8. Stop the program.
