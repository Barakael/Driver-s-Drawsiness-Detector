# Driver Drowsiness Detection

A real-time driver drowsiness detection system using computer vision and facial landmark detection.

## Features

- Real-time face and eye detection using webcam
- Eye aspect ratio (EAR) calculation to detect drowsiness
- Visual alerts when eyes are partially or fully closed
- Audio alarm (2 beeps) after 1.5 seconds of continuous eye closure
- macOS compatible audio alerts

## Requirements

- Python 3.10 or higher
- Webcam/Camera
- macOS (audio alerts configured for macOS)

## Installation

### 1. Clone the repository
```bash
git clone https://github.com/Barakael/Driver-s-Drawsiness-Detector.git
cd Driver-s-Drawsiness-Detector
```

### 2. Install Python dependencies
```bash
# Create virtual environment (optional but recommended)
python3 -m venv .venv
source .venv/bin/activate  # On macOS/Linux

# Install required packages
pip install opencv-python numpy scipy dlib
```

### 3. Install system dependencies (macOS)
```bash
# Install CMake (required for dlib)
brew install cmake
```

### 4. Download facial landmark model
The facial landmark detection model is required but not included in the repository due to its large size (95 MB).

**Download it using:**
```bash
curl -L -O http://dlib.net/files/shape_predictor_68_face_landmarks.dat.bz2
bzip2 -d shape_predictor_68_face_landmarks.dat.bz2
```

This will download and extract `shape_predictor_68_face_landmarks.dat` into your project directory.

## Usage

Run the program:
```bash
python "IDLE Code.py"
```

**Controls:**
- Press **'q'** to quit the program

## How It Works

1. **Eyes Open**: Green text "Eyes Open" is displayed
2. **Eyes Partially Closed (< 1.5 seconds)**: Red text "Eyes Partially Closed" appears
3. **Eyes Closed ≥ 1.5 seconds**: Red text "Alert: Eyes Closed" appears and 2 loud beep sounds play as an alarm

The system uses:
- **dlib** for face detection and facial landmark prediction
- **OpenCV** for video capture and image processing  
- **Eye Aspect Ratio (EAR)** algorithm to detect eye closure

## Project Structure

```
.
├── IDLE Code.py                              # Main program
├── shape_predictor_68_face_landmarks.dat     # Facial landmark model (download separately)
├── README.md                                 # This file
└── Read Me.txt                              # Original instructions
```

## Troubleshooting

### Camera Permission Issues
If the camera doesn't work, grant camera permissions:
- Go to **System Preferences > Security & Privacy > Privacy > Camera**
- Enable camera access for Terminal or your Python IDE

### CMake or dlib Installation Issues
Make sure you have system CMake installed (not just the Python package):
```bash
cmake --version  # Should show version 3.x or higher
```

## Credits

Original project concept and implementation for Windows.
Modified for macOS compatibility with updated audio alerts.

## License

This project is for educational purposes.
