import cv2
import numpy as np
import os

def extract_text_from_video(video_path, output_video_path="exp40_output_text_extraction.avi", log_file="exp40_extracted_text_log.txt"):
    """
    Extracts and localizes text regions from each frame of a video using OpenCV.
    Crops text regions, logs frame timestamps, and saves an annotated output video.
    """
    # 1. Open input video file
    cap = cv2.VideoCapture(video_path)
    if not cap.isOpened():
        raise FileNotFoundError(f"Unable to open video: {video_path}")

    fps = cap.get(cv2.CAP_PROP_FPS)
    if fps <= 0:
        fps = 30.0
    width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
    height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))

    print(f"Loaded video: {video_path}")
    print(f"Resolution: {width}x{height} | FPS: {fps:.2f}")

    # Scale down 4K resolution if needed for fast processing
    scale_ratio = 1.0
    if width > 1920:
        scale_ratio = 0.5
        proc_w, proc_h = int(width * scale_ratio), int(height * scale_ratio)
    else:
        proc_w, proc_h = width, height

    # 2. Setup VideoWriter
    fourcc = cv2.VideoWriter_fourcc(*'MJPG')
    out = cv2.VideoWriter(output_video_path, fourcc, fps, (proc_w, proc_h))

    # 3. Create MSER (Maximally Stable Extremal Regions) text detector
    mser = cv2.MSER_create() if hasattr(cv2, 'MSER_create') else None

    extracted_text_regions = []
    frame_idx = 0
    max_frames_to_process = 300  # Process up to 300 frames (~5 seconds at 60fps)

    print("Detecting and extracting text regions across video frames...")

    with open(log_file, "w") as log:
        log.write(f"=== VIDEO TEXT EXTRACTION REPORT ===\n")
        log.write(f"Input Video: {video_path}\n")
        log.write(f"Resolution: {width}x{height} | FPS: {fps:.2f}\n\n")

        while cap.isOpened() and frame_idx < max_frames_to_process:
            ret, frame = cap.read()
            if not ret:
                break

            frame_idx += 1
            timestamp_sec = frame_idx / fps

            if scale_ratio != 1.0:
                proc_frame = cv2.resize(frame, (proc_w, proc_h))
            else:
                proc_frame = frame.copy()

            gray = cv2.cvtColor(proc_frame, cv2.COLOR_BGR2GRAY)

            # Morphological Gradient for edge/text region enhancement
            kernel = cv2.getStructuringElement(cv2.MORPH_RECT, (9, 1))
            grad = cv2.morphologyEx(gray, cv2.MORPH_GRADIENT, kernel)
            _, thresh = cv2.threshold(grad, 0, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU)

            # Connect horizontally close text elements
            connected = cv2.morphologyEx(thresh, cv2.MORPH_CLOSE, kernel)
            contours, _ = cv2.findContours(connected, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)

            text_region_count = 0

            for cnt in contours:
                x, y, w, h = cv2.boundingRect(cnt)
                aspect_ratio = float(w) / h
                area = w * h

                # Text region heuristics: horizontal bounding box ratio
                if aspect_ratio > 1.5 and 20 < w < proc_w * 0.8 and 8 < h < proc_h * 0.3 and area > 150:
                    text_region_count += 1
                    cv2.rectangle(proc_frame, (x, y), (x + w, y + h), (0, 255, 0), 2)
                    cv2.putText(proc_frame, "Extracted Text Region", (x, max(15, y - 5)),
                                cv2.FONT_HERSHEY_SIMPLEX, 0.4, (0, 255, 0), 1)

                    # Save first 3 cropped text regions as image snippets
                    if len(extracted_text_regions) < 3 and frame_idx % 30 == 0:
                        crop_text = proc_frame[y:y + h, x:x + w]
                        snippet_filename = f"exp40_text_snippet_frame{frame_idx}_box{text_region_count}.jpg"
                        cv2.imwrite(snippet_filename, crop_text)
                        extracted_text_regions.append(snippet_filename)

            if text_region_count > 0:
                log.write(f"Frame {frame_idx:04d} (Time: {timestamp_sec:.2f}s): Found {text_region_count} text region(s)\n")

            out.write(proc_frame)

    cap.release()
    out.release()

    print(f"Video Text Extraction Completed! Processed {frame_idx} frames.")
    print(f"Text Extraction Log saved to: {log_file}")
    print(f"Annotated Video saved to: {output_video_path}")

    # Launch system video player
    try:
        os.startfile(os.path.abspath(output_video_path))
    except Exception:
        pass

if __name__ == "__main__":
    video_path = r"V:\14350696_3840_2160_60fps.mp4"
    if not os.path.exists(video_path):
        video_path = r"C:\Users\SANMUGA\OneDrive\Pictures\WhatsApp Video 2026-07-28 at 10.43.50 AM.mp4"

    extract_text_from_video(video_path)
