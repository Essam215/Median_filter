import cv2
import numpy as np
import imutils

image = cv2.imread('images.jfif')
denoised_image = cv2.medianBlur(image, 9)

rotated = imutils.rotate(denoised_image, 180)
rows, cols = image.shape[:2]

t_x = 5
t_y = 50
alpha = 5
beta = 20

translation_matrix = np.float32([[1, 0, t_x], [0, 1, t_y]])

translated_image = cv2.warpAffine(image, translation_matrix, (cols, rows))

contracted_image = cv2.convertScaleAbs(image, beta=beta, alpha=alpha)

denoised_image = cv2.medianBlur(image, 9)

cv2.imshow('Original Image', image)
cv2.imshow('Denoised Image', contracted_image)
cv2.waitKey(0)
cv2.destroyAllWindows()

