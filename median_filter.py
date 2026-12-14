import cv2
import numpy as np
from pathlib import Path

image_path = Path(__file__).resolve().parent / 'images.jfif'
image = cv2.imread(str(image_path), cv2.IMREAD_COLOR)
if image is None:
    raise FileNotFoundError(f'Could not load image: {image_path}')

denoised_image = cv2.medianBlur(image, 9)
rotated = cv2.rotate(denoised_image, cv2.ROTATE_180)
rows, cols = image.shape[:2]

t_x = 5
t_y = 50
alpha = 5
beta = 20

translation_matrix = np.float32([[1, 0, t_x], [0, 1, t_y]])

translated_image = cv2.warpAffine(image, translation_matrix, (cols, rows))

contracted_image = cv2.convertScaleAbs(image, beta=beta, alpha=alpha) # contract and brightness

denoised_image = cv2.medianBlur(image, 9) # median filter

cv2.imshow('Original Image', image)
cv2.imshow('Denoised Image', contracted_image)
cv2.waitKey(0)
cv2.destroyAllWindows()

