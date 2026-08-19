# 1. Start the program.

# 2. Import OpenCV and NumPy libraries.
import cv2
import numpy as np

# 3. Read the input image.
image_path = r"C:\Users\SANMUGA\OneDrive\Pictures\1776051040397.jpg"
image = cv2.imread(image_path)

if image is None:
    # Fallback to alternate image path
    image_path = r"C:\Users\SANMUGA\OneDrive\Pictures\e4384ab3191e0e9bd55ebb6f2f2aa19e.jpg"
    image = cv2.imread(image_path)

if image is None:
    raise FileNotFoundError("Image file not found.")

# 4. Convert image into grayscale.
gray_image = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

# 5. Create a structuring element.
kernel = np.ones((9, 9), np.uint8)

# 6. Apply Black Hat morphological operation.
black_hat_image = cv2.morphologyEx(gray_image, cv2.MORPH_BLACKHAT, kernel)

# Save output image
cv2.imwrite("exp24_output_black_hat.jpg", black_hat_image)
print("Saved exp24_output_black_hat.jpg successfully!")

# 7. Display original and processed images (with fallback for headless environments).
try:
    cv2.imshow("Original Image", image)
    cv2.imshow("Black Hat Image", black_hat_image)
    cv2.waitKey(2000)
    cv2.destroyAllWindows()
except cv2.error:
    print("GUI window display skipped; output saved to disk.")

# 8. Stop the program.
