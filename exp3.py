import cv2

# Replace with your image file
path = r"C:\Users\SANMUGA\OneDrive\Pictures\e4384ab3191e0e9bd55ebb6f2f2aa19e.jpg"
image = cv2.imread(path)

# Convert to grayscale
gray_image = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

# Detect edges using Canny
edges = cv2.Canny(gray_image, 100, 200)

# Save processed image with experiment number in filename
cv2.imwrite("exp3_output_edges.jpg", edges)

cv2.imshow("Original Image", image)
cv2.imshow("Edge Detected Image", edges)
cv2.waitKey(2000)
cv2.destroyAllWindows()