"""
Camera Module - Webcam Interface (Patched for macOS M1/M2)

This version adds:
- Explicit use of AVFoundation backend for macOS reliability
- Warm-up delay after opening the camera
- Retry logic for first-frame capture failures
"""

import cv2
import time


def open_camera():
    """
    Try to open the first available camera (macOS M1/M2 safe).
    """
    for index in range(5):  # test first 5 indexes
        camera = cv2.VideoCapture(index, cv2.CAP_AVFOUNDATION)
        if camera.isOpened():
            success, frame = camera.read()
            if success and frame is not None:
                print(f"✅ Using camera index {index}")
                return camera
            camera.release()
    raise RuntimeError("Could not open any camera - make sure it's connected and accessible!")

    # Give the camera time to warm up
    time.sleep(2)

    return camera


def get_frame(camera):
    """
    Capture a single frame from the camera with retry logic.
    
    Args:
        camera: Open camera object from open_camera()
        
    Returns:
        numpy.ndarray: BGR image frame as a numpy array
    """
    success, frame = camera.read()

    if not success or frame is None:
        # Retry once (sometimes the first read fails on macOS)
        success, frame = camera.read()
        if not success or frame is None:
            raise RuntimeError("Could not get a picture from the camera!")

    return frame
