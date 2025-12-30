# Smart Parking Slot Detection

This project demonstrates a simple **computer-vision** based system to detect and count open parking slots using OpenCV and a webcam. 

## Features
- Generates a synthetic parking layout image (`paper_with_slots.png`) with 10 rectangular slots arranged in a row.   
- Captures live video from a webcam and processes each frame in real time. [file:2]  
- Converts frames to HSV, thresholds bright slot boundaries, and applies morphological operations to reduce noise. 
- Detects contours corresponding to parking slots and counts those whose area exceeds a configurable threshold. 
- Overlays the detected slot contours and the current open-slot count on the video stream.

## Requirements
- Python 3.x 
- OpenCV (`cv2`) 
- NumPy [file:2]  
- A working webcam. 

## Installation
git clone <your-repo-url>
cd <your-repo-folder>
pip install opencv-python numpy

text

## Usage
python main.py

- Press the **q** key to quit the application and close all windows.

## How it works
- A blank white image is created and 10 equally spaced black rectangles are drawn to simulate parking slots. 
- The script opens the default webcam, resizes frames to 640x480, and converts them from BGR to HSV color space. 
- A color mask isolates bright regions using predefined lower and upper HSV bounds, followed by open/close morphological operations with a given kernel size. 
- Contours are extracted, filtered by area, and drawn in green on the original frame while the total count of open slots is displayed in red text.
