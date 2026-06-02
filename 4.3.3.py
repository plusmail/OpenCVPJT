import numpy as np
import cv2

orange, blue, cyan = (0, 165, 255), (255, 0, 0), (255, 255, 0)

white, black = (255, 255, 255), (0, 0, 0)
image = np.full((300, 500, 3), white, np.uint8)

print(image.shape)
print(image.shape[1] / 2) # 일반 나눗셈 250.0 float
print(image.shape[0] // 2) # 정수 나눗셈 250 int

center = (image.shape[1] // 2, image.shape[0] // 2) # x좌표가 넓이
pt1, pt2 = (300, 50), (100, 200)
shade = (pt2[0] + 2, pt2[1] + 2)

cv2.circle(image, center, 100, blue)
cv2.circle(image, pt1, 50, orange, 2)
cv2.circle(image, pt2, 70, cyan, 3, cv2.LINE_AA,)  # 원 내부 채움

font = cv2.FONT_HERSHEY_COMPLEX
cv2.putText(image, 'center blue', center, font, 3.0, blue)
cv2.putText(image, 'pt1  blue', shade, font, 1.0, blue)
cv2.putText(image, 'pt1  blue', pt2, font, 1.0, cyan)

cv2.imshow("draw circle", image)
cv2.waitKey(0)
cv2.destroyAllWindows()
