import numpy as np
import cv2

def onMouse(event, x,y, flags, param):
    if event == cv2.EVENT_LBUTTONDOWN:
        print(f'마우스 왼쪽 마우스 누르기 x={x}, y={y}')
    elif event == cv2.EVENT_RBUTTONDOWN:
        print(f'마우스 오른쪽 버튼 누르기 x={x}, y={y}')
    elif event == cv2.EVENT_RBUTTONUP:
        print(f'마우스 오른쪽 버튼 떼기 x={x}, y={y}')
    elif event == cv2.EVENT_LBUTTONDBLCLK:
        print(f'마우스 왼쪽 더블클릭 x={x}, y={y}')

image = np.full((200,300), 255, np.uint8)
title1, title2 = 'mouse event1', 'mouse event2'
cv2.imshow(title1, image)
cv2.imshow(title2, image)
cv2.setMouseCallback(title1, onMouse)
cv2.waitKey(0)
cv2.destroyAllWindows()