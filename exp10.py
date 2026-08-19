import cv2

# Load the image
image_path = r"C:\Users\SANMUGA\OneDrive\Pictures\e4384ab3191e0e9bd55ebb6f2f2aa19e.jpg"
img = cv2.imread(image_path)
if img is None:
    raise FileNotFoundError(f"Image not found: {image_path}")

# Rotate 90 degrees clockwise
rotated_img = cv2.rotate(img, cv2.ROTATE_90_CLOCKWISE)

# Save the rotated image with experiment 10 prefix
output_path = "exp10_output_rotated.png"
cv2.imwrite(output_path, rotated_img)
print(f"Saved {output_path}")