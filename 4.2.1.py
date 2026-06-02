import sys

import numpy as np
import cv2

if sys.platform == 'linux':
    ARROW = {
        65361: "왼족화살표",
        65362: "윗쪽화살표",
        65363: "오른쪽 화살표",
        65364: "아래쪽 화살표",
    }
elif sys.platform == 'darwin'  : #macOS
    ARROW = {
        63234: "왼족화살표",
        63232: "윗쪽화살표",
        63235: "오른쪽 화살표",
        63233: "아래쪽 화살표",
    }
else:
    ARROW = {
        2424832: "왼족화살표",
        2490368: "윗쪽화살표",
        2555904: "오른쪽 화살표",
        2621440: "아래쪽 화살표",
    }

switch_case = {
    ord('a'): 'a키 입력',
    ord('b'): 'b키 입력',
    0x41: "A키 입력",
    int('0x42', 16): "B키 입력",
    **ARROW

}

image = np.ones((200, 300), np.float32)

cv2.namedWindow("keyboard event")
cv2.imshow('keyboard event', image)

while True:
    key = cv2.waitKeyEx(100)
    if key == 27: break

    try:
        result = switch_case[key]

        print(result)
    except KeyError:
        result = -1

cv2.destroyAllWindows()
