import cv2
import numpy as np
from pathlib import Path

image_path = Path(__file__).resolve().parent / 'images.jfif'
image = cv2.imread(str(image_path), cv2.IMREAD_COLOR)
if image is None:
    raise FileNotFoundError(f'Could not load image: {image_path}')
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