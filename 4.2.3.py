import numpy as np
import cv2


def onChange(value):
    global origin, title
    bright = np.clip(origin.astype(np.int32) + value ,0, 255).astype(np.uint8)
    cv2.imshow(title, bright)

def onMouse(event, x, y, flags, param):
    cur = cv2.getTrackbarPos(bar_name, title)
    if event == cv2.EVENT_RBUTTONDOWN:
        new_val = min(cur + 10, 255)
        cv2.setTrackbarPos(bar_name, title, new_val)
    elif event == cv2.EVENT_LBUTTONDOWN:
        new_val = max(cur - 10, 0)
        cv2.setTrackbarPos(bar_name, title, new_val)

origin = np.zeros((300, 500), np.uint8)
title = 'track1'
bar_name = 'Brightness'
cv2.imshow(title, origin)
cv2.createTrackbar('Brightness',
                   title, 0, 255, onChange)
cv2.setMouseCallback(title, onMouse)
cv2.waitKey(0)
cv2.destroyAllWindows()
