import cv2
import numpy as np
import os

def count_faces(image_path, output_path="exp38_output_face_count.jpg"):
    """
    Detects and counts the number of human faces in an input image using OpenCV.
    """
    # 1. Read input image
    image = cv2.imread(image_path)
    if image is None:
        raise FileNotFoundError(f"Image not found at path: {image_path}")

    output_image = image.copy()
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    height, width = image.shape[:2]

    # Equalize histogram to enhance contrast for face detection
    gray_eq = cv2.equalizeHist(gray)

    # 2. Load OpenCV Haar Cascade Classifiers for Frontal Face Detection
    cascade_path = cv2.data.haarcascades + 'haarcascade_frontalface_default.xml'
    face_cascade = cv2.CascadeClassifier(cascade_path)

    if face_cascade.empty():
        raise RuntimeError(f"Unable to load cascade classifier from {cascade_path}")

    # 3. Detect faces using fine scaleFactor (1.05) and minNeighbors (3)
    raw_faces = face_cascade.detectMultiScale(
        gray_eq,
        scaleFactor=1.05,
        minNeighbors=3,
        minSize=(30, 30)
    )

    # Apply Non-Maximum Suppression (NMS) / Group Rectangles to remove duplicates
    faces, _ = cv2.groupRectangles(list(raw_faces) + list(raw_faces), groupThreshold=1, eps=0.2)

    face_count = len(faces)
    print(f"Face Counting Completed! Total faces detected: {face_count}")

    # 4. Draw bounding boxes around each face and label with number
    for idx, (x, y, w, h) in enumerate(faces, start=1):
        cv2.rectangle(output_image, (x, y), (x + w, y + h), (0, 255, 0), 3)
        cv2.putText(
            output_image,
            f"Face #{idx}",
            (x, max(25, y - 10)),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.7,
            (0, 255, 0),
            2
        )

    # 5. Overlay summary text banner on top of image
    banner_text = f"Total Faces Count: {face_count}"
    font = cv2.FONT_HERSHEY_SIMPLEX
    font_scale = max(0.8, min(width, height) / 500.0)
    
    # Draw background box for count banner
    (text_w, text_h), baseline = cv2.getTextSize(banner_text, font, font_scale, 2)
    cv2.rectangle(output_image, (20, 20), (35 + text_w, 45 + text_h), (0, 0, 0), -1)
    cv2.putText(output_image, banner_text, (25, 30 + text_h), font, font_scale, (0, 255, 255), 2, cv2.LINE_AA)

    # 6. Save output image
    cv2.imwrite(output_path, output_image)
    print(f"Saved face count result image to: {output_path}")

    # 7. Display images with GUI fallback
    try:
        cv2.imshow("Original Image", image)
        cv2.imshow("Face Counting Result", output_image)
        cv2.waitKey(2000)
        cv2.destroyAllWindows()
    except Exception:
        print("GUI window display skipped; output saved to disk.")

    return face_count

if __name__ == "__main__":
    image_path = r"C:\Users\SANMUGA\OneDrive\Pictures\88ef6f45d8f65d3a91b0dfbca46d7708[1].jpg"
    if not os.path.exists(image_path):
        image_path = r"C:\Users\SANMUGA\OneDrive\Pictures\1776051040397.jpg"

    count_faces(image_path)
