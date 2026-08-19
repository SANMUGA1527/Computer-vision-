# 1. Start the program.

# 2. Import OpenCV library.
import cv2

# 3. Read the input image.
image_path = r"C:\Users\SANMUGA\OneDrive\Pictures\e4384ab3191e0e9bd55ebb6f2f2aa19e.jpg"
image = cv2.imread(image_path)

if image is None:
    raise FileNotFoundError(f"Image not found at path: {image_path}")

# Create a copy for modification
modified_image = image.copy()

# 4. Select required Region of Interest (ROI).
height, width = image.shape[:2]
y1, y2 = int(height * 0.2), int(height * 0.5)
x1, x2 = int(width * 0.2), int(width * 0.5)

# 5. Crop the selected image region.
roi = image[y1:y2, x1:x2]

# Save cropped ROI
cv2.imwrite("exp18_output_cropped_roi.jpg", roi)

# 6. Copy ROI into another location (paste ROI at top-left corner).
roi_height, roi_width = roi.shape[:2]
modified_image[0:roi_height, 0:roi_width] = roi

# Save modified image
cv2.imwrite("exp18_output_pasted_roi.jpg", modified_image)

# 7. Display original and modified image.
cv2.imshow("Original Image", image)
cv2.imshow("Cropped ROI", roi)
cv2.imshow("Modified Image (ROI Pasted)", modified_image)
cv2.waitKey(2000)
cv2.destroyAllWindows()

# 8. Stop the program.
