import cv2
import numpy as np
import matplotlib.pyplot as plt

def analyze_histogram(image_path):
    # Read image
    image = cv2.imread(image_path)
    
    # Define color channels
    color_channels = ('b', 'g', 'r')
    
    plt.figure(figsize=(10, 5))
    
    for i, color in enumerate(color_channels):
        # Calculate histogram for each channel
        histogram = cv2.calcHist([image], [i], None, [256], [0, 256])
        plt.plot(histogram, color=color, label=f"{color.upper()} Channel")
        
    plt.xlim([0, 256])  # Pixel intensity range
    plt.title("Color Histogram Analysis")
    plt.xlabel("Pixel Intensity")
    plt.ylabel("Frequency")
    plt.legend()
    plt.show()

analyze_histogram("C:\Users\SANMUGA\OneDrive\Pictures\e4384ab3191e0e9bd55ebb6f2f2aa19e.jpg"") 
