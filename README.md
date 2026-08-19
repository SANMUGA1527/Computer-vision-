# Computer Vision Lab Experiments (OpenCV & Python)

This repository contains all **40 Computer Vision Laboratory Experiments** implemented in Python using OpenCV, NumPy, and Matplotlib.

---

## 🛠️ Setup Instructions for Another Device

### 1. Prerequisites
Ensure Python 3.8+ is installed on the target device (Windows, Linux, or macOS).

### 2. Install Required Dependencies
Open a terminal in the project directory and run:

```bash
pip install -r requirements.txt
```

---

## ✏️ How to Change Input File Paths (Image / Video) in Each Experiment

When running these experiments on another device or using your own media files, you can easily change the input image or video file path inside each script:

### 1. Open the Experiment File
Open the target experiment file (e.g. `exp1.py`, `exp27.py`, `exp40.py`) in any code editor.

### 2. Locate the File Path Variable
Go to the `if __name__ == "__main__":` section at the bottom of the script.

### 3. Update the Image / Video Path
Replace the file path with the absolute path to your image or video on the target device:

#### **For Image Experiments (e.g. `exp1.py` - `exp25.py`, `exp27.py`, `exp29.py` - `exp38.py`):**
```python
# Change this path to your image path on your device:
image_path = r"C:\Users\YourUsername\Pictures\your_image.jpg"
```

#### **For Video Experiments (e.g. `exp7.py`, `exp26.py`, `exp28.py`, `exp39.py`, `exp40.py`):**
```python
# Change this path to your video path on your device:
video_path = r"C:\Users\YourUsername\Videos\your_video.mp4"
```

> **💡 Note:** Always prefix Windows file paths with `r` (raw string format `r"C:\..."`) to avoid Python backslash escape sequence errors.

---

## 🚀 How to Run Experiments

### Run an Individual Experiment
To run any specific experiment (from `exp1.py` to `exp40.py`), open a terminal in this directory and execute:

```bash
python exp1.py
```
```bash
python exp27.py
```
```bash
python exp40.py
```

### Run All 40 Experiments Automatically
To run all 40 experiments sequentially in batch:

```bash
python -c "import os; [os.system(f'python exp{i}.py') for i in range(1, 41) if os.path.exists(f'exp{i}.py')]"
```

---

## 📋 Complete Experiment Catalog

| Exp # | Description | Default Input Type | Output File |
| :--- | :--- | :--- | :--- |
| **Exp 1** | Image Loading & Grayscale | Image | `exp1_output_grayscale.jpg` |
| **Exp 2** | Image Smoothing / Gaussian Blur | Image | `exp2_output_blurred.jpg` |
| **Exp 3** | Canny Edge Detection | Image | `exp3_output_edges.jpg` |
| **Exp 4** | Histogram Equalization | Image | `exp4_output_equalized.jpg` |
| **Exp 5** | Color Histogram Plotting | Image | `exp5_output_histogram.png` |
| **Exp 6** | Morphological Erosion | Image | `exp6_output_eroded.jpg` |
| **Exp 7** | Video Playback & Frame Capture | Video | `exp7_frame_1.png` |
| **Exp 8** | Morphological Dilation | Image | `exp8_output_dilated.png` |
| **Exp 9** | Image Resizing (2x & 0.5x) | Image | `exp9_output_bigger.png` |
| **Exp 10** | 90° Clockwise Rotation | Image | `exp10_output_rotated.png` |
| **Exp 11** | 180° Image Rotation | Image | `exp11_output_rotated_180.png` |
| **Exp 12** | 270° Counter-Clockwise Rotation | Image | `exp12_output_rotated_270.png` |
| **Exp 13** | Affine Transformation | Image | `exp13_output_affine_transformed.png` |
| **Exp 14** | Perspective Transformation | Image | `exp14_output_perspective_transformed.png` |
| **Exp 15** | Harris Corner Detection | Image | `exp15_output_harris_corners.png` |
| **Exp 16** | Sobel Edge Filtering (X, Y & Combined) | Image | `exp16_output_sobel_combined.png` |
| **Exp 17** | Text Watermarking Technique | Image | `exp17_output_watermarked.jpg` |
| **Exp 18** | ROI Cropping, Copying & Pasting | Image | `exp18_output_pasted_roi.jpg` |
| **Exp 19** | 8-Step Erosion Operation | Image | `exp19_output_eroded.jpg` |
| **Exp 20** | 8-Step Dilation Operation | Image | `exp20_output_dilated.jpg` |
| **Exp 21** | Morphological Opening | Image | `exp21_output_opened.jpg` |
| **Exp 22** | Morphological Closing | Image | `exp22_output_closed.jpg` |
| **Exp 23** | Top Hat Morphological Operation | Image | `exp23_output_top_hat.jpg` |
| **Exp 24** | Black Hat Morphological Operation | Image | `exp24_output_black_hat.jpg` |
| **Exp 25** | Watch & General Object Recognition | Image | `exp25_output_watch_recognition.jpg` |
| **Exp 26** | Video Frame Reversal | Video | `exp26_output_reversed.avi` |
| **Exp 27** | Human Face Detection | Image | `exp27_output_detected_faces.jpg` |
| **Exp 28** | Vehicle Detection in Video | Video | `exp28_output_vehicle_detection.avi` |
| **Exp 29** | Human Eye Detection | Image | `exp29_output_detected_eyes.jpg` |
| **Exp 30** | Human Smile Detection | Image | `exp30_output_detected_smiles.jpg` |
| **Exp 31** | Threshold-based Image Segmentation | Image | `exp31_output_binary_segmented.jpg` |
| **Exp 32** | Custom White Image with Corner Boxes | Generated Canvas | `exp32_output_corner_boxes.png` |
| **Exp 33** | Rectangle Shape Drawing | Generated Canvas | `exp33_output_rectangle.png` |
| **Exp 34** | Circle Shape Drawing | Generated Canvas | `exp34_output_circle.png` |
| **Exp 35** | Text String Overlay | Image | `exp35_output_text.jpg` |
| **Exp 36** | Color-based Background Subtraction | Image | `exp36_output_bg_subtracted.jpg` |
| **Exp 37** | Color-based Foreground Subtraction | Image | `exp37_output_fg_subtracted.jpg` |
| **Exp 38** | Face Counting Algorithm | Image | `exp38_output_face_count.jpg` |
| **Exp 39** | Reverse Video Playback in Slow Motion | Video | `exp39_output_reversed_slow_motion.avi` |
| **Exp 40** | Video Text Extraction & Localization | Video | `exp40_output_text_extraction.avi` |
