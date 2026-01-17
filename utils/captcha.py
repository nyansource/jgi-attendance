import sys
sys.dont_write_bytecode = True
import cv2
import numpy as np
import pytesseract
from io import BytesIO
from PIL import Image


def solve_captcha(captcha_bytes: bytes, whitelist: str = "ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789") -> str:
    img = Image.open(BytesIO(captcha_bytes)).convert("L")
    arr = np.array(img)
    _, thresh = cv2.threshold(arr, 150, 255, cv2.THRESH_BINARY)
    config = f"--psm 7 -c tessedit_char_whitelist={whitelist}"
    text = pytesseract.image_to_string(thresh, config=config)
    return text.strip()


def solve_captcha_from_url(session, url: str) -> str:
    resp = session.get(url)
    resp.raise_for_status()
    return solve_captcha(resp.content)
