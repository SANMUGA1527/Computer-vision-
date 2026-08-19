# Import OpenCV library
import cv2

# Read video file
video_path = r"C:\Users\SANMUGA\OneDrive\Pictures\WhatsApp Video 2026-07-28 at 10.43.50 AM.mp4"
video = cv2.VideoCapture(video_path)

# Check video availability
if not video.isOpened():
    raise FileNotFoundError(f"Unable to open video: {video_path}")

# Read and save the first few frames
frame_count = 0
while frame_count < 3:
    ret, frame = video.read()
    if not ret:
        break

    output_path = f"exp7_frame_{frame_count + 1}.png"
    cv2.imwrite(output_path, frame)
    print(f"Saved {output_path}")
    frame_count += 1

# Release resources
video.release()