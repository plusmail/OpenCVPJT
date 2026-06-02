import numpy as np
import cv2

image = np.zeros((300,400))
image[:, 150:] = 10
image[200:400] = 200
# image.fill(45)

title1, title2 = 'pos1', 'pos2'

cv2.namedWindow(title1, cv2.WINDOW_NORMAL)
cv2.namedWindow(title2)
cv2.moveWindow(title1, 350,150)
cv2.moveWindow(title2, 400,50)

cv2.imshow(title1,image)
cv2.imshow(title2,image)
cv2.waitKey(0)
cv2.destroyAllWindows()