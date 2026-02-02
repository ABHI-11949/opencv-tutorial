import cv2
import os

# Video file path
video_path = "WIN_20260106_22_53_05_Pro.mp4"
cap = cv2.VideoCapture(video_path)

# Folder jahan frames save honge
output_folder = "frames"
os.makedirs(output_folder, exist_ok=True)

frame_count = 0

while True:
    ret, frame = cap.read()
    if not ret:
        print("Video finished")
        break

    # Frame ko image file ke roop me save karo
    frame_filename = os.path.join(output_folder, f"frame_{frame_count:04d}.jpg")
    cv2.imwrite(frame_filename, frame)

    frame_count += 1

cap.release()
print(f"Total {frame_count} frames saved in '{output_folder}' folder")
