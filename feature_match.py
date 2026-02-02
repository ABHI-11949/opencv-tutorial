import numpy as np
import cv2

# Read images
img1 = cv2.imread('WIN_20260106_23_25_17_Pro.jpg')
img2 = cv2.imread('WIN_20260107_10_47_45_Pro.jpg')

# Convert to grayscale
img1_bw = cv2.cvtColor(img1, cv2.COLOR_BGR2GRAY)
img2_bw = cv2.cvtColor(img2, cv2.COLOR_BGR2GRAY)

# ORB detector
orb = cv2.ORB_create()

# Detect keypoints and descriptors
kp1, des1 = orb.detectAndCompute(img1_bw, None)
kp2, des2 = orb.detectAndCompute(img2_bw, None)

# Brute Force Matcher with Hamming distance
bf = cv2.BFMatcher(cv2.NORM_HAMMING, crossCheck=True)

# Match descriptors
matches = bf.match(des1, des2)

# Sort matches by distance
matches = sorted(matches, key=lambda x: x.distance)

# Draw top 20 matches
matched_img = cv2.drawMatches(
    img1, kp1,
    img2, kp2,
    matches[:20], None
)

# Resize for display
matched_img = cv2.resize(matched_img, (1000, 650))

# Show result
cv2.imshow("Feature Match (ORB)", matched_img)
cv2.waitKey(0)
cv2.destroyAllWindows()
