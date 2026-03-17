import pytesseract
import cv2
import numpy as np

pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"

def extract_text(image):

    # Convert PIL → OpenCV
    img = np.array(image)

    # Convert to grayscale
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

    # Increase contrast
    gray = cv2.convertScaleAbs(gray, alpha=2, beta=0)

    # Threshold to highlight text
    thresh = cv2.threshold(gray, 150, 255, cv2.THRESH_BINARY)[1]

    # Remove noise
    kernel = np.ones((2,2), np.uint8)
    processed = cv2.dilate(thresh, kernel, iterations=1)

    # OCR with table-friendly mode
    text = pytesseract.image_to_string(processed, config="--psm 6")

    return text