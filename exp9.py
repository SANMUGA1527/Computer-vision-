import cv2

# Read the image
image_path = r"C:\Users\SANMUGA\OneDrive\Pictures\e4384ab3191e0e9bd55ebb6f2f2aa19e.jpg"
image = cv2.imread(image_path)
if image is None:
    raise FileNotFoundError(f"Image not found: {image_path}")

# Resize to a bigger size (2x scaling)
bigger_image = cv2.resize(image, None, fx=2, fy=2, interpolation=cv2.INTER_LINEAR)
# Resize to a smaller size (0.5x scaling)
smaller_image = cv2.resize(image, None, fx=0.5, fy=0.5, interpolation=cv2.INTER_AREA)

# Save images with experiment 9 prefix
cv2.imwrite("exp9_output_original.png", image)
cv2.imwrite("exp9_output_bigger.png", bigger_image)
cv2.imwrite("exp9_output_smaller.png", smaller_image)

print("Saved exp9_output_original.png, exp9_output_bigger.png, and exp9_output_smaller.png")