import cv2

config = r"A:\opencvpractice\deploy.prototxt"
model = r"A:\opencvpractice\res10_300x300_ssd_iter_140000.caffemodel"
image_path = r"A:\opencvpractice\WIN_20260119_20_48_59_Pro.jpg"

net = cv2.dnn.readNetFromCaffe(config, model)

# FORCE CPU (important)
net.setPreferableBackend(cv2.dnn.DNN_BACKEND_OPENCV)
net.setPreferableTarget(cv2.dnn.DNN_TARGET_CPU)

print("Empty net:", net.empty())

image = cv2.imread(image_path)
if image is None:
    print("Image not loaded")
    exit()

image = cv2.resize(image, (800, int(image.shape[0] * 800 / image.shape[1])))
(h, w) = image.shape[:2]

blob = cv2.dnn.blobFromImage(
    image, 1.0, (300, 300),
    (104.0, 177.0, 123.0),
    False, False
)

print("Blob shape:", blob.shape)

net.setInput(blob)
detections = net.forward()

print("Detections OK")

for i in range(detections.shape[2]):
    confidence = detections[0, 0, i, 2]
    if confidence > 0.3:
        box = detections[0, 0, i, 3:7] * [w, h, w, h]
        (x1, y1, x2, y2) = box.astype("int")
        cv2.rectangle(image, (x1, y1), (x2, y2), (0, 255, 0), 2)

cv2.imshow("DNN Face Detection", image)
cv2.waitKey(0)
cv2.destroyAllWindows()
