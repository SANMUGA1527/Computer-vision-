import cv2

path = r"C:\Users\SANMUGA\OneDrive\Pictures\e4384ab3191e0e9bd55ebb6f2f2aa19e.jpg"
img = cv2.imread(path)
gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

# Save processed image in the same project directory
cv2.imwrite("output_grayscale.jpg", gray)

cv2.imshow("Original", img)
cv2.imshow("Grayscale", gray)
cv2.waitKey(2000)
cv2.destroyAllWindows()