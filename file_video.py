import cv2

# Video file path
cap = cv2.VideoCapture("WIN_20260106_22_53_05_Pro.mp4")

# Check if file opened
if not cap.isOpened():
    print("Video file cannot be opened")
    exit()

while True:
    ret, frame = cap.read()
    if not ret:
        print("Video finished")
        break

    cv2.imshow("Video", frame)

    # Press 'q' to exit
    if cv2.waitKey(25) & 0xFF == ord('q'):
        break

# Release resources
cap.release()
cv2.destroyAllWindows()
