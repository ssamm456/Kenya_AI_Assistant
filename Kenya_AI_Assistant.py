
import streamlit as st

st.set_page_config(
    page_title="Kenya AI Voice Assistant",
    page_icon="🇰🇪"
)

st.title("🇰🇪 Kenya AI Voice Assistant")

st.write("Karibu! Welcome to your Kenyan AI assistant.")

language = st.selectbox(
    "Choose your language",
    ["English", "Kiswahili"]
)

st.subheader("Talk to your assistant")

question = st.text_input("Type your question here:")

if st.button("Send"):
    if question:
        if language == "Kiswahili":
            st.write("Umesema:", question)
            st.write("Karibu! Nitajitahidi kukusaidia.")
        else:
            st.write("You said:", question)
            st.write("Welcome! I am ready to help you.")
