# Car Plate Detector

A simple Python project that detects vehicle license plates from a video file using OpenCV and a Haar Cascade model.

## How It Works
1. **Loads Resources:** Checks for and loads the Haar Cascade classifier (`plate_number.xml`) and input video (`video/car.mp4`).
2. **Reads & Converts Frames:** Reads the video frame by frame and converts each frame to grayscale for faster detection.
3. **Detects License Plates:** Scans the grayscale frame using `detectMultiScale` to find regions matching license plate patterns.
4. **Auto-Pauses & Zooms In:** When a new plate is detected, the video pauses automatically, increments the counter, draws a blue box around the plate, and displays an enlarged preview (`500x200`) in the top-left corner.
5. **Resets for the Next Car:** Once the user presses `C` to resume and no plate is seen for 10 consecutive frames (`RESET_FRAMES = 10`), the detector resets so the same car isn't counted twice.

## Tech Stack
* Python 3.x (`os` and `time` are built-in)
* OpenCV (`opencv-python`)

## Project Files
* `main.py` - Main script to run the plate detector
* `plate_number.xml` - Pre-trained Haar Cascade model
* `video/car.mp4` - Input video file
* `requirements.txt` - Required Python library (`opencv-python`)

## How to Run

1. **Clone the repository:**
   ```bash
   git clone [https://github.com/Cheachannrithy/car-plate-detector.git](https://github.com/Cheachannrithy/car-plate-detector.git)
   cd car-plate-detector