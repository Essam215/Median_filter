import cv2
import numpy as np
import imutils 

image = cv2.imread("images.jfif")

(h, w) = image.shape[:2]

new_w = int(w * 0.5)
new_h = int(h * 0.5)

scaled_image = cv2.resize(image, (new_w, new_h))

cv2.imshow("Original Image", image)
cv2.imshow("Sized Image", scaled_image)

cv2.waitKey(0)

cv2.destroyAllWindows()