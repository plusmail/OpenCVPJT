import cv2
import numpy as np
from PIL import ImageFont, ImageDraw, Image
import os

def find_korean_font():
    candidates = [
        '/usr/share/fonts/truetype/nanum/NanumGothic.ttf',       # 가장 기본
        '/usr/share/fonts/truetype/nanum/NanumBarunGothic.ttf',
        '/usr/share/fonts/truetype/nanum/NanumMyeongjo.ttf',
        '/usr/share/fonts/nanum/NanumGothic.ttf',
    ]
    for path in candidates:
        if os.path.exists(path):
            print(f'폰트 찾음: {path}')
            return path
    raise FileNotFoundError('한글 폰트를 찾을 수 없습니다. fonts-nanum 설치하세요.')

def put_korean_text(img, text, pos, font_size=30, color=(255,255,255)):
    img_rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
    img_pil = Image.fromarray(img_rgb)
    draw    = ImageDraw.Draw(img_pil)
    font    = ImageFont.truetype(font_path, font_size)
    draw.text(pos, text, font=font, fill=color)
    return cv2.cvtColor(np.array(img_pil), cv2.COLOR_RGB2BGR)

# 폰트 자동 탐색
font_path = find_korean_font()

image = np.zeros((300, 500, 3), np.uint8)
image = put_korean_text(image, "안녕하세요.", (50, 50),  font_size=40)
image = put_korean_text(image, "영남인재교육원", (50, 120), font_size=30, color=(0,255,0))



cv2.imshow('han', image)
cv2.waitKey(0)
cv2.destroyAllWindows()