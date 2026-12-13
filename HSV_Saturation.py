import cv2
import numpy as np

image = cv2.imread('images.jfif', cv2.COLOR_GRAY2BGR)
hsv_image = cv2.cvtColor(image, cv2.COLOR_BGR2HSV)

saturation_channel = hsv_image[:, :, 1]

multiplier = float(input("enter the saturation multiplier : "))

saturation_channel = np.clip(saturation_channel * multiplier, 0, 255)
hsv_image[:, :, 1] = saturation_channel

modified_image = cv2.cvtColor(hsv_image, cv2.COLOR_HSV2BGR)

cv2.imshow("Original Image", image)
cv2.imshow("Modified Saturation Image", modified_image)

cv2.waitKey(0)
cv2.destroyAllWindows()