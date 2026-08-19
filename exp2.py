import cv2
image = cv2.imread("s"C:\Users\SANMUGA\OneDrive\Pictures\e4384ab3191e0e9bd55ebb6f2f2aa19e.jpg")  # Replace with your image file
blurred_image = cv2.GaussianBlur(image, (15, 15), 0)  # (15, 15) is the kernel size
cv2.imshow("Original Image", image)
cv2.imshow("Blurred Image", blurred_image)
cv2.waitKey(0)
cv2.destroyAllWindows()