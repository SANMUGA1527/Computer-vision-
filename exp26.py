import cv2
import os

def reverse_and_play_video(input_video_path):
    # 1. Open input video file
    cap = cv2.VideoCapture(input_video_path)
    
    if not cap.isOpened():
        raise FileNotFoundError(f"Unable to open video at path: {input_video_path}")

    # 2. Get video properties (FPS, width, height)
    fps = cap.get(cv2.CAP_PROP_FPS)
    if fps <= 0:
        fps = 30.0
    width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
    height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))

    print(f"Reading video: {input_video_path}")
    print(f"Resolution: {width}x{height} | FPS: {fps:.2f}")

    # 3. Read all frames into memory
    frames = []
    while True:
        ret, frame = cap.read()
        if not ret:
            break
        frames.append(frame)

    cap.release()
    total_frames = len(frames)
    print(f"Successfully loaded {total_frames} frames.")

    if total_frames == 0:
        print("Error: No frames found in video.")
        return

    # 4. Reverse the frames list
    print("Reversing video frames...")
    reversed_frames = frames[::-1]

    # 5. Save as .avi (Motion JPEG codec - natively supported across Windows and media players)
    output_avi = "exp26_output_reversed.avi"
    fourcc_mjpg = cv2.VideoWriter_fourcc(*'MJPG')
    out_avi = cv2.VideoWriter(output_avi, fourcc_mjpg, fps, (width, height))

    for frame in reversed_frames:
        out_avi.write(frame)
    out_avi.release()
    print(f"Reversed AVI video saved to: {output_avi}")

    # 6. Save as .mp4
    output_mp4 = "exp26_output_reversed.mp4"
    fourcc_mp4 = cv2.VideoWriter_fourcc(*'mp4v')
    out_mp4 = cv2.VideoWriter(output_mp4, fourcc_mp4, fps, (width, height))

    for frame in reversed_frames:
        out_mp4.write(frame)
    out_mp4.release()
    print(f"Reversed MP4 video saved to: {output_mp4}")

    # 7. Launch video in Windows default media player
    try:
        print("Launching reversed video in system media player...")
        os.startfile(os.path.abspath(output_avi))
    except Exception as e:
        print(f"System launch notice: {e}")

if __name__ == "__main__":
    video_path = r"V:\WhatsApp Video 2026-03-02 at 1.37.09 PM.mp4"
    if not os.path.exists(video_path):
        video_path = r"C:\Users\SANMUGA\OneDrive\Pictures\WhatsApp Video 2026-07-28 at 10.43.50 AM.mp4"

    reverse_and_play_video(video_path)
