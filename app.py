import streamlit as st
from PIL import Image

from ocr_module import extract_text
from nutrition_parser import parse_nutrition
from llm_reasoning import ask_llm
from comparison_module import compare_products
from speech_module import speak

st.title("AI Retail Product Nutrition Analyzer")

st.write("Upload a product image to analyze nutrition and ask questions.")

img1 = st.file_uploader("Upload Product Image 1")

img2 = st.file_uploader("Upload Product Image 2 (Optional for Comparison)")

nutrition1 = {}
nutrition2 = {}

if img1:

    image1 = Image.open(img1)

    st.image(image1)

    # OCR extraction
    text1 = extract_text(image1)

    # SHOW OCR TEXT (for debugging)
    st.subheader("OCR Extracted Text")
    st.write(text1)

    # Parse nutrients
    nutrition1 = parse_nutrition(text1)

    st.subheader("Extracted Nutrition Product 1")
    st.write(nutrition1)


if img2:

    image2 = Image.open(img2)

    st.image(image2)

    text2 = extract_text(image2)

    nutrition2 = parse_nutrition(text2)

    st.subheader("Extracted Nutrition Product 2")

    st.write(nutrition2)

    comparison = compare_products(nutrition1,nutrition2)

    st.subheader("Product Comparison")

    st.write(comparison)


question = st.text_input("Ask a question about the product")

if question and nutrition1:

    answer = ask_llm(question,nutrition1)

    st.subheader("AI Answer")

    st.write(answer)

    speak(answer)