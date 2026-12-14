import cv2
from pathlib import Path

image_path = Path(__file__).resolve().parent / 'images.jfif'
grey_image = cv2.imread(str(image_path), cv2.IMREAD_GRAYSCALE)
if grey_image is None:
    raise FileNotFoundError(f'Could not load image: {image_path}')

rgb_image = cv2.cvtColor(grey_image, cv2.COLOR_GRAY2RGB)

rgb_image[:,:,0] = 0
rgb_image[:, :, 1] = 0

bgr_image = cv2.cvtColor(rgb_image, cv2.COLOR_RGB2BGR)

cv2.imshow("grey Image", grey_image)
cv2.imshow("rgb image", bgr_image)

cv2.waitKey(0)
cv2.destroyAllWindows()
