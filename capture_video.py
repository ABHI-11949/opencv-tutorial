import cv2

cap = cv2.VideoCapture(0)

# camera check
if not cap.isOpened():
    print("could not open the camera")
    exit()

while True:
    ret, frame = cap.read()
    if not ret:
        print("failed to grab frame")
        break

    cv2.imshow("camera", frame)

    # q press karne par band
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
