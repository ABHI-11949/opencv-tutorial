import numpy as np
import cv2 as cv

# Read image
img = cv.imread('WIN_20260106_23_25_17_Pro.jpg')

# Convert to grayscale
gray = cv.cvtColor(img, cv.COLOR_BGR2GRAY)

# Create SIFT detector
sift = cv.SIFT_create()

# Detect keypoints
kp = sift.detect(gray, None)

# Draw keypoints
img_kp = cv.drawKeypoints(
    gray, kp, None,
    flags=cv.DRAW_MATCHES_FLAGS_DRAW_RICH_KEYPOINTS
)

# Save output image
cv.imwrite('keypoints.jpg', img_kp)

# Display image
cv.imshow("SIFT Keypoints", img_kp)
cv.waitKey(0)
cv.destroyAllWindows()
