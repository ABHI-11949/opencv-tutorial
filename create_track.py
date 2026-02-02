import cv2
import numpy as np

def nothing(x):
    pass

# Create black image
img = np.zeros((300, 512, 3), np.uint8)

cv2.namedWindow('Trackbars')

# Create trackbars
cv2.createTrackbar('R', 'Trackbars', 0, 255, nothing)
cv2.createTrackbar('G', 'Trackbars', 0, 255, nothing)
cv2.createTrackbar('B', 'Trackbars', 0, 255, nothing)

while True:
    r = cv2.getTrackbarPos('R', 'Trackbars')
    g = cv2.getTrackbarPos('G', 'Trackbars')
    b = cv2.getTrackbarPos('B', 'Trackbars')

    img[:] = [b, g, r]  # OpenCV uses BGR
    cv2.imshow('Trackbars', img)

    if cv2.waitKey(1) & 0xFF == 27:  # ESC to exit
        break

cv2.destroyAllWindows()
