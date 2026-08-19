import cv2
import numpy as np
import os

def detect_vehicles_in_video(video_path, output_path="exp28_output_vehicle_detection.avi"):
    # 1. Open input video file
    cap = cv2.VideoCapture(video_path)
    if not cap.isOpened():
        raise FileNotFoundError(f"Unable to open video: {video_path}")

    # Get video attributes
    fps = cap.get(cv2.CAP_PROP_FPS)
    if fps <= 0:
        fps = 30.0
    width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
    height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
    
    print(f"Loaded video: {video_path}")
    print(f"Resolution: {width}x{height} | FPS: {fps:.2f}")

    # Scale down processing resolution if 4K for fast processing
    scale_ratio = 1.0
    if width > 1920:
        scale_ratio = 0.5
        proc_w, proc_h = int(width * scale_ratio), int(height * scale_ratio)
    else:
        proc_w, proc_h = width, height

    # 2. Create VideoWriter for output
    fourcc = cv2.VideoWriter_fourcc(*'MJPG')
    out = cv2.VideoWriter(output_path, fourcc, fps, (proc_w, proc_h))

    # 3. Initialize Background Subtractor MOG2 for vehicle detection
    bg_subtractor = cv2.createBackgroundSubtractorMOG2(history=500, varThreshold=50, detectShadows=True)
    kernel = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (5, 5))

    # Load Car Haar Cascade if available
    car_cascade = None
    cascade_file = cv2.data.haarcascades + 'haarcascade_car.xml'
    if hasattr(cv2, 'CascadeClassifier') and os.path.exists(cascade_file):
        car_cascade = cv2.CascadeClassifier(cascade_file)

    frame_idx = 0
    max_frames_to_process = 300  # Process up to 300 frames (~5 seconds at 60fps)
    sample_frame_saved = False

    print("Detecting vehicles across video frames...")

    while cap.isOpened() and frame_idx < max_frames_to_process:
        ret, frame = cap.read()
        if not ret:
            break

        frame_idx += 1

        # Resize frame if 4K for efficient detection
        if scale_ratio != 1.0:
            proc_frame = cv2.resize(frame, (proc_w, proc_h))
        else:
            proc_frame = frame.copy()

        gray = cv2.cvtColor(proc_frame, cv2.COLOR_BGR2GRAY)
        vehicles_detected = 0

        # Method A: Haar Cascade Car Detection (if available)
        if car_cascade and not car_cascade.empty():
            cars = car_cascade.detectMultiScale(gray, scaleFactor=1.1, minNeighbors=3, minSize=(40, 40))
            for (x, y, w, h) in cars:
                cv2.rectangle(proc_frame, (x, y), (x + w, y + h), (0, 255, 0), 3)
                cv2.putText(proc_frame, "Vehicle", (x, max(20, y - 8)), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 255, 0), 2)
                vehicles_detected += 1

        # Method B: Background Subtraction & Contour Filtering (Motion-based Vehicle Detection)
        if vehicles_detected == 0:
            fg_mask = bg_subtractor.apply(gray)
            # Threshold & Morphological operations to clean noise
            _, thresh = cv2.threshold(fg_mask, 200, 255, cv2.THRESH_BINARY)
            opening = cv2.morphologyEx(thresh, cv2.MORPH_OPEN, kernel)
            dilation = cv2.dilate(opening, kernel, iterations=2)

            contours, _ = cv2.findContours(dilation, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)

            for cnt in contours:
                area = cv2.contourArea(cnt)
                # Filter for vehicle scale
                min_area = (proc_w * proc_h) * 0.005
                max_area = (proc_w * proc_h) * 0.35
                if min_area < area < max_area:
                    x, y, w, h = cv2.boundingRect(cnt)
                    aspect_ratio = float(w) / h
                    if 0.5 <= aspect_ratio <= 3.5:
                        cv2.rectangle(proc_frame, (x, y), (x + w, y + h), (0, 255, 0), 3)
                        cv2.putText(proc_frame, "Vehicle Detected", (x, max(20, y - 8)),
                                    cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 255, 0), 2)
                        vehicles_detected += 1

        # Save sample frame image
        if not sample_frame_saved and frame_idx > 10:
            cv2.imwrite("exp28_output_vehicle_frame.jpg", proc_frame)
            sample_frame_saved = True

        # Write frame to output video
        out.write(proc_frame)

    cap.release()
    out.release()

    print(f"Vehicle Detection Completed! Processed {frame_idx} frames.")
    print(f"Output Video Saved to: {output_path}")

    # Launch system video player
    try:
        os.startfile(os.path.abspath(output_path))
    except Exception:
        pass

if __name__ == "__main__":
    video_path = r"V:\14350696_3840_2160_60fps.mp4"
    if not os.path.exists(video_path):
        video_path = r"C:\Users\SANMUGA\OneDrive\Pictures\WhatsApp Video 2026-07-28 at 10.43.50 AM.mp4"

    detect_vehicles_in_video(video_path)
