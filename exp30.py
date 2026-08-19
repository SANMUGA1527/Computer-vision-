import cv2
import numpy as np
import os

def detect_smiles(image_path, output_path="exp30_output_detected_smiles.jpg"):
    # 1. Read input image
    image = cv2.imread(image_path)
    if image is None:
        raise FileNotFoundError(f"Image not found at path: {image_path}")

    output_image = image.copy()
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    height, width = image.shape[:2]

    # 2. Load OpenCV Haar Cascade Classifiers for Face and Smile Detection
    face_cascade_path = cv2.data.haarcascades + 'haarcascade_frontalface_default.xml'
    smile_cascade_path = cv2.data.haarcascades + 'haarcascade_smile.xml'

    face_cascade = cv2.CascadeClassifier(face_cascade_path)
    smile_cascade = cv2.CascadeClassifier(smile_cascade_path)

    total_smiles_detected = 0

    # 3. Detect faces first to constrain smile search region to the mouth area
    faces = face_cascade.detectMultiScale(
        gray,
        scaleFactor=1.1,
        minNeighbors=5,
        minSize=(30, 30)
    )

    if len(faces) > 0:
        print(f"Found {len(faces)} face region(s). Detecting smiles inside lower face ROIs...")
        for (fx, fy, fw, fh) in faces:
            # Draw bounding box around face
            cv2.rectangle(output_image, (fx, fy), (fx + fw, fy + fh), (0, 255, 0), 2)
            cv2.putText(output_image, "Face", (fx, max(20, fy - 8)), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 255, 0), 1)

            # Crop Region of Interest (ROI) for lower face where smile/mouth is located
            mouth_offset_y = int(fh * 0.45)
            roi_gray_mouth = gray[fy + mouth_offset_y:fy + fh, fx:fx + fw]
            roi_color_mouth = output_image[fy + mouth_offset_y:fy + fh, fx:fx + fw]

            # Detect smiles inside mouth ROI
            smiles = smile_cascade.detectMultiScale(
                roi_gray_mouth,
                scaleFactor=1.5,
                minNeighbors=15,
                minSize=(25, 15)
            )

            for (sx, sy, sw, sh) in smiles:
                # Draw yellow bounding box around each detected smile
                cv2.rectangle(roi_color_mouth, (sx, sy), (sx + sw, sy + sh), (0, 255, 255), 2)
                cv2.putText(roi_color_mouth, "Smile", (sx, max(15, sy - 5)), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 255, 255), 1)
                total_smiles_detected += 1

    else:
        # Fallback: Detect smiles across the entire image
        print("No faces detected; searching for smiles across full image...")
        smiles = smile_cascade.detectMultiScale(gray, scaleFactor=1.7, minNeighbors=20, minSize=(25, 25))
        for (sx, sy, sw, sh) in smiles:
            cv2.rectangle(output_image, (sx, sy), (sx + sw, sy + sh), (0, 255, 255), 2)
            cv2.putText(output_image, "Smile", (sx, max(20, sy - 5)), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 255, 255), 1)
            total_smiles_detected += 1

    print(f"Smile Detection Completed! Total smiles detected: {total_smiles_detected}")

    # 4. Save output image
    cv2.imwrite(output_path, output_image)
    print(f"Saved smile detection result to: {output_path}")

    # 5. Display images with GUI fallback
    try:
        cv2.imshow("Original Image", image)
        cv2.imshow("Smile Detection Result", output_image)
        cv2.waitKey(2000)
        cv2.destroyAllWindows()
    except Exception:
        print("GUI window display skipped; output saved to disk.")

if __name__ == "__main__":
    image_path = r"C:\Users\SANMUGA\OneDrive\Pictures\1776051040397.jpg"
    if not os.path.exists(image_path):
        image_path = r"C:\Users\SANMUGA\OneDrive\Pictures\e4384ab3191e0e9bd55ebb6f2f2aa19e.jpg"

    detect_smiles(image_path)
