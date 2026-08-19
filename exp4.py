import cv2
import numpy as np

# Replace with your image file
path = r"C:\Users\SANMUGA\OneDrive\Pictures\e4384ab3191e0e9bd55ebb6f2f2aa19e.jpg"
image = cv2.imread(path)

# Convert to grayscale
gray_image = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

# Apply histogram equalization
equalized_image = cv2.equalizeHist(gray_image)

# Save processed image with experiment number in filename
cv2.imwrite("exp4_output_equalized.jpg", equalized_image)

cv2.imshow("Original Grayscale Image", gray_image)
cv2.imshow("Histogram Equalized Image", equalized_image)
cv2.waitKey(2000)
cv2.destroyAllWindows()