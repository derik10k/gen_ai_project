import streamlit as st
import pandas as pd
import numpy as np
from dotenv import load_dotenv
import os

# Load .env file
load_dotenv()
HUGGINGFACE_TOKEN = os.getenv("HUGGINGFACE_TOKEN")

# Home Page
if page == "🏠 Home":
    st.title("🚑 Health AI Dashboard")
    st.write("Welcome! Your environment is ready and Streamlit is running smoothly.")
    
    # Show HuggingFace token status
    if HUGGINGFACE_TOKEN:
        st.write(f"HuggingFace Token Loaded: {HUGGINGFACE_TOKEN[:6]}...")  # show first 6 chars only
    else:
        st.write("HuggingFace Token not found. Please check your .env file.")

# Page config
st.set_page_config(page_title="🚑 Health AI Dashboard", layout="wide")

# Sidebar for navigation
st.sidebar.title("Navigation")
page = st.sidebar.radio("Go to", ["🏠 Home", "🧑‍⚕️ AI Health Chat", "🦠 Disease Prediction", "💊 Treatment Plans", "📊 Analytics"])

# Home Page
if page == "🏠 Home":
    st.title("🚑 Health AI Dashboard")
    st.write("Welcome! Your environment is ready and Streamlit is running smoothly.")

# AI Health Chat
elif page == "🧑‍⚕️ AI Health Chat":
    st.title("🧑‍⚕️ AI Health Chat")
    user_input = st.text_input("Enter your health question:")
    if user_input:
        st.write(f"🤖 AI Response: Sorry, I’m just a demo for now. You asked: {user_input}")

# Disease Prediction
elif page == "🦠 Disease Prediction":
    st.title("🦠 Disease Prediction")
    age = st.number_input("Enter your age", min_value=0, max_value=120, step=1)
    symptoms = st.text_area("Enter symptoms (comma separated)")
    if st.button("Predict"):
        st.success("🔍 Predicted Result: Demo - No disease detected.")

# Treatment Plans
elif page == "💊 Treatment Plans":
    st.title("💊 Treatment Plans")
    condition = st.selectbox("Select a condition", ["Diabetes", "Hypertension", "Heart Disease"])
    if st.button("Show Plan"):
        st.info(f"📋 Suggested treatment plan for {condition}: (Demo Content)")

# Analytics
elif page == "📊 Analytics":
    st.title("📊 Health Data Analytics")
    data = pd.DataFrame(
        np.random.randn(20, 2),
        columns=["Heart Rate", "Blood Pressure"]
    )
    st.line_chart(data)
    st.bar_chart(data)
