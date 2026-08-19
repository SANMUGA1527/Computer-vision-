import cv2
import numpy as np
import os

def detect_faces(image_path, output_path="exp27_output_detected_faces.jpg"):
    # 1. Read input image
    image = cv2.imread(image_path)
    if image is None:
        raise FileNotFoundError(f"Image not found at path: {image_path}")

    output_image = image.copy()
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    height, width = image.shape[:2]

    faces = []

    # 2. Haar Cascade Classifier for Frontal Face Detection
    if hasattr(cv2, 'CascadeClassifier'):
        cascade_path = getattr(cv2.data, 'haarcascades', '') + 'haarcascade_frontalface_default.xml'
        if os.path.exists(cascade_path):
            face_cascade = cv2.CascadeClassifier(cascade_path)
            if not face_cascade.empty():
                detected = face_cascade.detectMultiScale(
                    gray, scaleFactor=1.1, minNeighbors=5, minSize=(30, 30)
                )
                faces = list(detected)

    # 3. Contour Detection Fallback
    if len(faces) == 0:
        hsv = cv2.cvtColor(image, cv2.COLOR_BGR2HSV)
        lower_skin = np.array([0, 20, 70], dtype=np.uint8)
        upper_skin = np.array([20, 255, 255], dtype=np.uint8)
        mask = cv2.inRange(hsv, lower_skin, upper_skin)
        mask = cv2.GaussianBlur(mask, (5, 5), 0)

        contours, _ = cv2.findContours(mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
        for cnt in contours:
            area = cv2.contourArea(cnt)
            if area > (width * height * 0.02):
                x, y, w, h = cv2.boundingRect(cnt)
                aspect_ratio = float(h) / w
                if 0.8 <= aspect_ratio <= 1.8:
                    faces.append((x, y, w, h))

    print(f"Face Detection Completed. Detected {len(faces)} face region(s).")

    # 4. Draw green bounding boxes and labels around detected human faces
    for (x, y, w, h) in faces:
        cv2.rectangle(output_image, (x, y), (x + w, y + h), (0, 255, 0), 3)
        cv2.putText(
            output_image,
            "Face Detected",
            (x, max(25, y - 10)),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.7,
            (0, 255, 0),
            2
        )

    # 5. Save output image
    cv2.imwrite(output_path, output_image)
    print(f"Saved result image to: {output_path}")

    # 6. Display images with GUI fallback
    try:
        cv2.imshow("Original Image", image)
        cv2.imshow("Face Detection Result", output_image)
        cv2.waitKey(2000)
        cv2.destroyAllWindows()
    except Exception:
        print("GUI window display skipped; output saved to disk.")

if __name__ == "__main__":
    # Image path specified by the user
    image_path = r"V:\RUNDEV\IMG20260605172009.jpg.jpeg"
    if not os.path.exists(image_path):
        image_path = r"C:\Users\SANMUGA\OneDrive\Pictures\e4384ab3191e0e9bd55ebb6f2f2aa19e.jpg"

    detect_faces(image_path)
