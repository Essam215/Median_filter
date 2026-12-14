import cv2
import numpy as np
from skimage.restoration import denoise_tv_chambolle
from pathlib import Path

image_path = Path(__file__).resolve().parent / 'images.jfif'
original_image = cv2.imread(str(image_path), cv2.IMREAD_GRAYSCALE)
if original_image is None:
    raise FileNotFoundError(f'Could not load image: {image_path}')

source = original_image.astype(np.float32) / 255.0
denoised_image = denoise_tv_chambolle(source, weight=0.1)
denoised_image = np.clip(denoised_image * 255.0, 0, 255).astype(np.uint8)

cv2.imshow("Orignal Image", original_image)
cv2.imshow("Denoised Image", denoised_image)

cv2.waitKey(0)
cv2.destroyAllWindows()
