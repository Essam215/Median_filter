import cv2
import numpy as np
from scipy.signal import wiener

original_image = cv2.imread("noisy_Image.jfif", cv2.IMREAD_GRAYSCALE)

filtered = wiener(original_image.astype(np.float32), (5,5))

filtered = np.clip(filtered, 0, 255).astype(np.uint8)

cv2.imshow("Original Image", original_image)
cv2.imshow("filtered Image", filtered)

cv2.waitKey(0)
cv2.destroyAllWindows()