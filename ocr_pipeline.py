import cv2
import numpy as np
import easyocr
import streamlit as st


# temporarily save the OCR model (in RAM) so it doesn't reload every time a button is clicked in Streamlit 
@st.cache_resource
def load_ocr_reader():      # loads the English OCR text extractor (on CPU)
    return easyocr.Reader(['en'], gpu=False)


# cleans and sharpen the image so EasyOCR can read small text on wrappers
def preprocess_image(image):
    # convert the uploaded image to RGB first
    img = np.array(image.convert("RGB"))  # then convert into a numpy array for OpenCV to process on the image

    # make it black and white so colors don't mess with our OCR
    gray = cv2.cvtColor(img, cv2.COLOR_RGB2GRAY)

    # boost contrast using CLAHE to properly deal with glare and shadows
    clahe = cv2.createCLAHE(clipLimit=2.5, tileGridSize=(8, 8)) 
    contrast = clahe.apply(gray)

    # 3x3 sharpening kernel to make small, blurry letters visible for OCR
    kernel = np.array([
        [0, -1, 0],
        [-1, 5, -1],
        [0, -1, 0]
    ])
    sharpened = cv2.filter2D(contrast, -1, kernel)
    return sharpened


# run EasyOCR on the processed image and join the detected words into one string
def extract_text_from_image(processed_img):
    # grab the saved EasyOCR reader
    reader = load_ocr_reader()

    # detail=0 gives us just the extracted text without other info like coordinates or confidence scores
    results = reader.readtext(processed_img, detail=0)

    # join all detected text into one string for displaying in GUI
    text = ""
    for i in range(len(results)):
        text = text + results[i]
        if i < len(results) - 1:     # add a comma and space after every item except the last one
            text = text + ", "
    return text