import cv2
import matplotlib.pyplot as plt
from skimage.feature import local_binary_pattern

# Read image in grayscale
image = cv2.imread("image.jpg", cv2.IMREAD_GRAYSCALE)

# LBP parameters
radius = 1
points = 8 * radius

# Apply LBP
lbp = local_binary_pattern(image, points, radius, method="default")

# Show original and LBP images
plt.figure(figsize=(10, 5))

plt.subplot(1, 2, 1)
plt.imshow(image, cmap="gray")
plt.title("Original Image")
plt.axis("off")

plt.subplot(1, 2, 2)
plt.imshow(lbp, cmap="gray")
plt.title("LBP Image")
plt.axis("off")

plt.show()  