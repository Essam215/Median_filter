import cv2
import numpy as np


#cube
image = np.ones((500, 500, 3), np.uint8) # we can * 255 to make it white

cv2.rectangle(image, (100, 300), (300, 100), color = (0, 255, 0,),thickness=-1 ,)
cv2.rectangle(image, (200, 400), (400, 200),  (0, 0, 255),-1)

cv2.line(image, (100, 300), (200, 400), color = (0, 255, 0))
cv2.line(image, (300, 100), (400, 200), color = (0, 0, 255))

cv2.line(image, (300, 300), (400, 400), color = (0, 255, 0))
cv2.line(image, (100, 100), (200, 200), color = (0, 0, 255))


cv2.putText(image, text="hello", org=(250, 250), fontFace=cv2.FONT_HERSHEY_COMPLEX, fontScale=1.2 , color=(255, 0 , 0), thickness=2)

cv2.imshow("Square", image)

#circle

image2 = np.ones((500, 500, 3), dtype= np.uint8) * 255

cv2.circle(image2, center= (250, 250), radius= 50, color= (0, 255, 0), thickness=-1)

cv2.imshow("Circle", image2)


# smily face


image3 = np.ones((500, 500, 3), dtype= np.uint8) * 255

cv2.circle(image3, center=(250, 250), radius=250, color=(0, 0 , 0), thickness=2)


cv2.circle(image3, center=(120, 100), radius= 25, color=(0, 0, 0), thickness= -1)
cv2.circle(image3, center=(350 , 100), radius= 25, color=(0, 0, 0), thickness= -1)

cv2.line(image3, pt1=(250, 200), pt2=(200, 300), color=(0, 0, 255))
cv2.line(image3, pt1=(250, 200), pt2=(300, 300), color=(0, 0, 255))
cv2.line(image3, pt1=(300, 300), pt2=(200, 300), color=(0, 0, 255))

cv2.ellipse(image3, center=(250, 350), axes=(100, 50), angle=0, startAngle=0, endAngle=180, color=(0, 0, 255), thickness=3)
cv2.imshow("Smily Face", image3)

cv2.waitKey(0)
cv2.destroyAllWindows()