
import numpy as np 
import cv2 
# Load a color image in grayscale 
img = cv2.imread(r"pexels-chetanvlad-1595655.jpg",1) 
cv2.imshow(img) 
cv2.waitKey(0) 
cv2.destroyAllWindows() 