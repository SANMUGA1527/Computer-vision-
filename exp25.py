import cv2
import numpy as np
import os

def detect_watch_or_object(image_path):
    # 1. Read input image
    image = cv2.imread(image_path)
    if image is None:
        raise FileNotFoundError(f"Image not found at path: {image_path}")

    output_image = image.copy()
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

    # 2. Pre-processing: Apply Gaussian Blur
    blurred = cv2.GaussianBlur(gray, (5, 5), 0)
    edges = cv2.Canny(blurred, 50, 150)

    # 3. Detect Circular Watch Dial shapes using Hough Circles
    circles = cv2.HoughCircles(
        blurred,
        cv2.HOUGH_GRADIENT,
        dp=1.2,
        minDist=50,
        param1=100,
        param2=30,
        minRadius=20,
        maxRadius=int(min(image.shape[:2]) / 2)
    )

    detected_count = 0

    if circles is not None:
        circles = np.uint16(np.around(circles))
        for i in circles[0, :]:
            center_x, center_y, radius = int(i[0]), int(i[1]), int(i[2])
            # Draw circular boundary for watch face
            cv2.circle(output_image, (center_x, center_y), radius, (0, 255, 0), 3)
            # Draw center point
            cv2.circle(output_image, (center_x, center_y), 3, (0, 0, 255), -1)
            # Add label
            label_x = max(0, center_x - radius)
            label_y = max(20, center_y - radius - 10)
            cv2.putText(
                output_image,
                "Watch / Clock",
                (label_x, label_y),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.7,
                (0, 255, 0),
                2
            )
            detected_count += 1

    # 4. Contour Detection fallback for rectangular/square watch bodies
    contours, _ = cv2.findContours(edges, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    for cnt in contours:
        area = cv2.contourArea(cnt)
        if area > 1000:
            x, y, w, h = cv2.boundingRect(cnt)
            aspect_ratio = float(w) / h
            if 0.7 <= aspect_ratio <= 1.3 and detected_count == 0:
                cv2.rectangle(output_image, (x, y), (x + w, y + h), (255, 0, 0), 3)
                cv2.putText(
                    output_image,
                    "Detected Watch Object",
                    (x, max(20, y - 10)),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    0.7,
                    (255, 0, 0),
                    2
                )
                detected_count += 1
                break

    # Save output image
    output_path = "exp25_output_watch_recognition.jpg"
    cv2.imwrite(output_path, output_image)
    print(f"Watch Recognition Completed. Detected objects: {detected_count}")
    print(f"Saved result to {output_path}")

    # Display images with fallback
    try:
        cv2.imshow("Original Image", image)
        cv2.imshow("Watch Recognition Result", output_image)
        cv2.waitKey(2000)
        cv2.destroyAllWindows()
    except cv2.error:
        print("GUI window display skipped; result image saved to disk.")

if __name__ == "__main__":
    # Primary image path
    image_path = r"C:\Users\SANMUGA\OneDrive\Pictures\e4384ab3191e0e9bd55ebb6f2f2aa19e.jpg"
    
    if not os.path.exists(image_path):
        image_path = r"C:\Users\SANMUGA\OneDrive\Pictures\WhatsApp Image 2024-10-09 at 11.23.06 PM.jpeg"

    detect_watch_or_object(image_path)