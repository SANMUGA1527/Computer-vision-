import cv2
import numpy as np
import os

def detect_eyes(image_path, output_path="exp29_output_detected_eyes.jpg"):
    # 1. Read input image
    image = cv2.imread(image_path)
    if image is None:
        raise FileNotFoundError(f"Image not found at path: {image_path}")

    output_image = image.copy()
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    height, width = image.shape[:2]

    # 2. Load OpenCV Haar Cascade Classifiers for Face and Eye Detection
    face_cascade_path = cv2.data.haarcascades + 'haarcascade_frontalface_default.xml'
    eye_cascade_path = cv2.data.haarcascades + 'haarcascade_eye.xml'

    face_cascade = cv2.CascadeClassifier(face_cascade_path)
    eye_cascade = cv2.CascadeClassifier(eye_cascade_path)

    total_eyes_detected = 0

    # 3. Detect faces first to constrain eye search region
    faces = face_cascade.detectMultiScale(
        gray,
        scaleFactor=1.1,
        minNeighbors=5,
        minSize=(30, 30)
    )

    if len(faces) > 0:
        print(f"Found {len(faces)} face region(s). Detecting eyes inside face ROIs...")
        for (fx, fy, fw, fh) in faces:
            # Draw subtle bounding box around face
            cv2.rectangle(output_image, (fx, fy), (fx + fw, fy + fh), (0, 255, 0), 2)
            cv2.putText(output_image, "Face", (fx, max(20, fy - 8)), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 255, 0), 1)

            # Crop Region of Interest (ROI) for upper face where eyes are located
            roi_gray = gray[fy:fy + int(fh * 0.6), fx:fx + fw]
            roi_color = output_image[fy:fy + int(fh * 0.6), fx:fx + fw]

            # Detect eyes inside face ROI
            eyes = eye_cascade.detectMultiScale(roi_gray, scaleFactor=1.1, minNeighbors=3, minSize=(15, 15))
            for (ex, ey, ew, eh) in eyes:
                # Draw cyan bounding box around each detected eye
                cv2.rectangle(roi_color, (ex, ey), (ex + ew, ey + eh), (255, 255, 0), 2)
                cv2.putText(roi_color, "Eye", (ex, max(15, ey - 5)), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 255, 0), 1)
                total_eyes_detected += 1
    else:
        # Fallback: Detect eyes across the entire image if face cascade returns no faces
        print("No faces detected; searching for eyes across full image...")
        eyes = eye_cascade.detectMultiScale(gray, scaleFactor=1.1, minNeighbors=5, minSize=(20, 20))
        for (ex, ey, ew, eh) in eyes:
            cv2.rectangle(output_image, (ex, ey), (ex + ew, ey + eh), (255, 255, 0), 2)
            cv2.putText(output_image, "Eye", (ex, max(20, ey - 5)), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 255, 0), 1)
            total_eyes_detected += 1

    print(f"Eye Detection Completed! Total eyes detected: {total_eyes_detected}")

    # 4. Save output image
    cv2.imwrite(output_path, output_image)
    print(f"Saved eye detection result to: {output_path}")

    # 5. Display images with GUI fallback
    try:
        cv2.imshow("Original Image", image)
        cv2.imshow("Eye Detection Result", output_image)
        cv2.waitKey(2000)
        cv2.destroyAllWindows()
    except Exception:
        print("GUI window display skipped; output saved to disk.")

if __name__ == "__main__":
    image_path = r"C:\Users\SANMUGA\OneDrive\Pictures\1776051040397.jpg"
    if not os.path.exists(image_path):
        image_path = r"C:\Users\SANMUGA\OneDrive\Pictures\e4384ab3191e0e9bd55ebb6f2f2aa19e.jpg"

    detect_eyes(image_path)
