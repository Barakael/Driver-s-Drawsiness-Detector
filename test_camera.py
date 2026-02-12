import cv2
import sys

print("Testing camera access...")
cap = cv2.VideoCapture(0)

if not cap.isOpened():
    print("ERROR: Cannot access camera!")
    print("Please grant camera permissions to Terminal in:")
    print("System Preferences > Security & Privacy > Privacy > Camera")
    sys.exit(1)

print("Camera opened successfully!")
print("Reading a test frame...")

ret, frame = cap.read()
if ret:
    print(f"Successfully captured frame: {frame.shape}")
    print("Camera is working!")
else:
    print("ERROR: Could not read frame from camera")

cap.release()
print("\nCamera test complete. You can now run the main program.")
