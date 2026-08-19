import cv2

image_path = r"C:\Users\SANMUGA\OneDrive\Pictures\e4384ab3191e0e9bd55ebb6f2f2aa19e.jpg"
image = cv2.imread(image_path)
if image is None:
    raise FileNotFoundError(f"Image not found: {image_path}")

flipped_image = cv2.flip(image, 1)
rotated_image = cv2.rotate(flipped_image, cv2.ROTATE_180)

# Save output image with exp11 prefix
output_path = "exp11_output_rotated_180.png"
cv2.imwrite(output_path, rotated_image)
print(f"Saved {output_path}")