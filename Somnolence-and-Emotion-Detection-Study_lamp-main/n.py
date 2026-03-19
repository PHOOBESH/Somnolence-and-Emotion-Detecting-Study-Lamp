import dlib
import cv2

# Load any test image you have (replace with your actual image path)
image_path = "D:/Somnolence-and-Emotion-Detection-Study_lamp-main/sample_face.jpg"
img = cv2.imread(image_path)

if img is None:
    print("Failed to load image. Check the path.")
    exit()

gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

detector = dlib.get_frontal_face_detector()

rects = detector(gray, 0)

print(f"Number of faces detected: {len(rects)}")
