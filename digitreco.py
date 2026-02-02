import cv2
import numpy as np

digits = cv2.imread(
    r"A:\opencvpractice\Screenshot 2026-01-07 110435.png",
    cv2.IMREAD_GRAYSCALE
)

if digits is None:
    print("ERROR: digits.png not found")
    exit()

# Split image into 20x20 cells
cells = [np.hsplit(row, 100) for row in np.vsplit(digits, 50)]
cells = np.array(cells)

train_data = cells[:, :50].reshape(-1, 400).astype(np.float32)
labels = np.repeat(np.arange(10), 250)[:, np.newaxis]

knn = cv2.ml.KNearest_create()
knn.train(train_data, cv2.ml.ROW_SAMPLE, labels)

print("KNN trained successfully")
