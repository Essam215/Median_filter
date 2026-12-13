import cv2
import numpy as np
import imutils


grey_image = cv2.imread('images.jfif', cv2.IMREAD_GRAYSCALE)

rgb_image = cv2.cvtColor(grey_image, cv2.COLOR_GRAY2RGB)

rgb_image[:,:,0] = 0
rgb_image[:, :, 1] = 0

bgr_image = cv2.cvtColor(rgb_image, cv2.COLOR_RGB2BGR)

cv2.imshow("grey Image", grey_image)
cv2.imshow("rgb image", bgr_image)

cv2.waitKey(0)
cv2.destroyAllWindows()
