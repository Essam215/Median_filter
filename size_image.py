import cv2
import numpy as np
from skimage.restoration import denoise_tv_chambolle
from pathlib import Path


image = cv2. imread('images.jfif')

# colors (24 byte to 8)
grey_image = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

#colors (8 byte to 24 byte)
rgb_image = cv2.cvtColor(grey_image, cv2.COLOR_GRAY2RGB)
rgb_image[:, :, 0] = 0
rgb_image[:, :, 1] = 0
bgr_image = cv2.cvtColor(rgb_image, cv2.COLOR_RGB2BGR)

#hsv (saturation)
hsv_image = cv2.cvtColor(image, cv2.COLOR_BGR2HSV)
hsv_image[:, :, 1] = np.clip(hsv_image[:, :, 1] * 2, 0, 255)
saturation_image = cv2.cvtColor(hsv_image, cv2.COLOR_HSV2BGR)

#median filter
median_image = cv2.medianBlur(image, 9)

#rotation
rotated = cv2.rotate(image, cv2.ROTATE_180)

#translation
rows, cols = image.shape[:2]
matrix = np.float32([[1, 0, 5], [0, 1, 50]])
translated_image = cv2.warpAffine(image, matrix, (cols, rows))


#contract and brightness
adjusted_image = cv2.convertScaleAbs(image, beta=20, alpha=5)


#scale
scaled_image = cv2.resize(image, (int(cols * 0.5), int(rows * 0.5)))



# tv
lambda_reg = 0.9
tv_denoised_image = denoise_tv_chambolle(image, weight = lambda_reg)

cv2.imshow("Original", image)
cv2.imshow("Grayscale", grey_image)
cv2.imshow("Blue Image", bgr_image)
cv2.imshow("Saturation", saturation_image)
cv2.imshow("Median Filter", median_image)
cv2.imshow("Rotation", rotated)
cv2.imshow("Translation", translated_image)
cv2.imshow("Brightness", adjusted_image)
cv2.imshow("Resized", scaled_image)
cv2.imshow("TV Image", tv_denoised_image)

cv2.waitKey(0)
cv2.destroyAllWindows()
