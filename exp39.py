import cv2
import os

def play_reversed_slow_motion(video_path, slow_factor=0.5, output_path="exp39_output_reversed_slow_motion.avi"):
    """
    Reads a video, reverses its frame order, and generates/plays a slow-motion video.
    slow_factor: 0.5 means half-speed (2x slower playback).
    """
    # 1. Open input video file
    cap = cv2.VideoCapture(video_path)
    if not cap.isOpened():
        raise FileNotFoundError(f"Unable to open video at path: {video_path}")

    # Get original video properties
    orig_fps = cap.get(cv2.CAP_PROP_FPS)
    if orig_fps <= 0:
        orig_fps = 60.0

    width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
    height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))

    # Scale down 4K resolution to 1080p for efficient playback and rendering
    scale_ratio = 1.0
    if width > 1920:
        scale_ratio = 0.5
        proc_w, proc_h = int(width * scale_ratio), int(height * scale_ratio)
    else:
        proc_w, proc_h = width, height

    slow_fps = max(1.0, orig_fps * slow_factor)

    print(f"Loaded video: {video_path}")
    print(f"Original Resolution: {width}x{height} | FPS: {orig_fps:.2f}")
    print(f"Slow Motion Target FPS: {slow_fps:.2f} (Speed: {slow_factor}x)")

    # 2. Read frames into memory (up to 300 frames for 4K 60fps performance)
    frames = []
    max_frames = 300
    frame_idx = 0

    while cap.isOpened() and frame_idx < max_frames:
        ret, frame = cap.read()
        if not ret:
            break
        frame_idx += 1
        if scale_ratio != 1.0:
            frame = cv2.resize(frame, (proc_w, proc_h))
        frames.append(frame)

    cap.release()
    total_frames = len(frames)
    print(f"Loaded {total_frames} frames into memory.")

    if total_frames == 0:
        print("Error: No frames found.")
        return

    # 3. Reverse the frame sequence
    print("Reversing frame order for reverse playback...")
    reversed_frames = frames[::-1]

    # 4. Write reversed slow-motion video file (Motion JPEG AVI codec for universal Windows playback)
    fourcc = cv2.VideoWriter_fourcc(*'MJPG')
    out = cv2.VideoWriter(output_path, fourcc, slow_fps, (proc_w, proc_h))

    for frame in reversed_frames:
        out.write(frame)

    out.release()
    print(f"Reversed slow-motion video saved successfully to: {output_path}")

    # 5. Save sample preview frame
    cv2.imwrite("exp39_output_slow_motion_frame.jpg", reversed_frames[0])

    # 6. Display playback or launch system video player
    frame_delay = max(1, int(1000.0 / slow_fps))
    print(f"Playing reversed video in slow motion (Frame delay: {frame_delay} ms)... Press 'q' to stop.")

    for frame in reversed_frames:
        try:
            cv2.imshow("Reversed Slow Motion Video Playback (Press 'q' to Quit)", frame)
            if cv2.waitKey(frame_delay) & 0xFF == ord('q'):
                print("Playback interrupted by user.")
                break
        except Exception:
            break

    try:
        cv2.destroyAllWindows()
    except Exception:
        pass

    # Launch in system video player
    try:
        os.startfile(os.path.abspath(output_path))
    except Exception:
        pass

if __name__ == "__main__":
    video_path = r"V:\14350696_3840_2160_60fps.mp4"
    if not os.path.exists(video_path):
        video_path = r"C:\Users\SANMUGA\OneDrive\Pictures\WhatsApp Video 2026-07-28 at 10.43.50 AM.mp4"

    play_reversed_slow_motion(video_path, slow_factor=0.5)
