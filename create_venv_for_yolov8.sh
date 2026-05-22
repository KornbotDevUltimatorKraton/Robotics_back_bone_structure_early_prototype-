# Create venv in target directory
python3 -m venv .venv_yolov8

# Activate venv
source .venv_yolov8/bin/activate

# Install YOLOv8 and OpenCV
pip install ultralytics opencv-python

# Run your script
python yolov8_realtime.py
