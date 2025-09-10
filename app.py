#pip install streamlit google-generativeai
import streamlit as st
import google.generativeai as genai

# Configure Gemini API
genai.configure(api_key="your API Key")  # Replace with your actual key

# Initialize model
model = genai.GenerativeModel('gemini-2.5-flash')

# Streamlit UI
st.set_page_config(page_title="AI Email Generator", page_icon="✉️")
st.title("✉️ AI Email Generator (Google Gemini)")
st.markdown("Create quick, professional emails using Google's Gemini Pro.")

# Inputs
recipient = st.text_input("Recipient", placeholder="e.g. HR Manager")
purpose = st.text_input("Purpose", placeholder="e.g. Leave request")
points = st.text_area("Key Points", placeholder="e.g. I need 2 days off due to a family emergency.")

# Button to generate
if st.button("Generate Email"):
    if not recipient or not purpose or not points:
        st.warning("Please fill in all the fields.")
    else:
        with st.spinner("Generating email..."):
            prompt = f"""
            Write a professional email to {recipient}.
            Purpose: {purpose}.
            Include these key points: {points}.
            Use a polite and clear tone.
            """
            try:
                response = model.generate_content(prompt)
                st.success("Email generated successfully!")
                st.text_area("Generated Email", value=response.text, height=300)
            except Exception as e:
                st.error(f"Something went wrong: {e}")
