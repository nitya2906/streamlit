import streamlit as st
import cv2
import numpy as np
from PIL import Image

st.set_page_config(page_title="Plant Disease Detection Chatbot", page_icon="🌱")

st.title("🌿 Plant Disease Detection Chatbot")
st.write("Describe the problem or upload a leaf image")

# Chat memory
if "chat" not in st.session_state:
    st.session_state.chat = []

# Text-based detection
def detect_from_text(text):
    text = text.lower()

    if "yellow" in text:
        return "Chlorosis", [
            "Ensure proper sunlight",
            "Avoid overwatering",
            "Apply nitrogen fertilizer"
        ]
    elif "brown spots" in text:
        return "Leaf Spot Disease", [
            "Remove infected leaves",
            "Use neem oil or fungicide",
            "Avoid water on leaves"
        ]
    elif "white powder" in text:
        return "Powdery Mildew", [
            "Apply sulfur fungicide",
            "Improve air circulation"
        ]
    else:
        return "Unknown Disease", [
            "Upload a clear leaf image",
            "Consult agriculture expert"
        ]

# Image processing
def detect_from_image(image):
    img = np.array(image)
    img = cv2.resize(img, (224, 224))
    gray = cv2.cvtColor(img, cv2.COLOR_RGB2GRAY)
    intensity = np.mean(gray)

    if intensity < 100:
        return "Fungal Infection", [
            "Apply fungicide",
            "Maintain proper plant spacing"
        ]
    else:
        return "Healthy Plant", [
            "Continue regular care",
            "Monitor plant weekly"
        ]

# Text input
user_text = st.text_input("Type plant symptoms")

if user_text:
    disease, steps = detect_from_text(user_text)
    st.session_state.chat.append(("Farmer", user_text))
    response = f"Disease: {disease}\n"
    for i, step in enumerate(steps, 1):
        response += f"{i}. {step}\n"
    st.session_state.chat.append(("Bot", response))

# Image upload
image_file = st.file_uploader("Upload leaf image", type=["jpg", "png"])

if image_file:
    image = Image.open(image_file)
    st.image(image)
    disease, steps = detect_from_image(image)

    response = f"Disease: {disease}\n"
    for i, step in enumerate(steps, 1):
        response += f"{i}. {step}\n"
    st.session_state.chat.append(("Bot", response))

# Display chat
for sender, msg in st.session_state.chat:
    st.markdown(f"**{sender}:** {msg}")
