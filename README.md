# Face Detection Project

This project demonstrates face detection and recognition using Python and OpenCV.

## Project Structure

- `recognition.py` - Original face recognition script (requires face_recognition library)
- `embeddings.py` - Original embeddings creation script (requires face_recognition library)
- `simple_recognition.py` - Simplified version using only OpenCV (no face_recognition dependency)
- `simple_embeddings.py` - Simplified embeddings creation (no face_recognition dependency)
- `ref_name.pkl` - Reference names database
- `ref_embed.pkl` - Face embeddings database

## Requirements

### For Original Scripts
- Python 3.x
- face_recognition
- opencv-python
- numpy
- cmake (for building dlib)
- dlib

### For Simplified Scripts (Recommended)
- Python 3.x
- opencv-python
- numpy

## Installation

### Option 1: Use Simplified Scripts (Recommended)
```bash
pip install opencv-python numpy
```

### Option 2: Use Original Scripts
```bash
# Install system dependencies first (Windows)
# Download and install CMake from https://cmake.org/

pip install face-recognition opencv-python numpy
```

## Running the Project

### Using Simplified Scripts

1. **Create embeddings database:**
   ```bash
   python simple_embeddings.py
   ```
   Follow the prompts to add people to the database.

2. **Run face detection:**
   ```bash
   python simple_recognition.py
   ```
   Press 'q' to quit the application.

### Using Original Scripts

1. **Create embeddings database:**
   ```bash
   python embeddings.py
   ```
   - Enter name and ID when prompted
   - Press 's' to capture face when ready
   - Press 'q' to quit

2. **Run face recognition:**
   ```bash
   python recognition.py
   ```
   - The camera will start and detect faces
   - Press 'q' to quit

## Features

- Real-time face detection using webcam
- Face recognition with stored embeddings
- Simple database management using pickle files
- Cross-platform compatibility (Windows, Linux, macOS)

## Troubleshooting

### Camera Issues
If you get "Camera index out of range" error:
- Make sure you have a webcam connected
- Try different camera indices in the code (change `VideoCapture(0)` to `VideoCapture(1)`)
- Check if other applications are using the camera

### face_recognition Installation Issues
If you have trouble installing face_recognition:
- Use the simplified scripts instead (simple_recognition.py and simple_embeddings.py)
- Install CMake system-wide before installing face_recognition
- Consider using conda: `conda install -c conda-forge face_recognition`

## Notes

- The simplified scripts use dummy embeddings for demonstration
- Original scripts provide actual face recognition capabilities
- All data is stored locally in pickle files
- No internet connection required for basic functionality
