import streamlit as st
import os
from google import genai

st.set_page_config(page_title="My AI Video Studio")

st.title("My AI Video Studio")
st.subheader("Create Your Own Videos with AI 🚀")

topic = st.text_input("Video kis topic par banani hai?")

language = st.selectbox(
    "Video ki language",
    ["Hindi", "English", "Hinglish"]
)

duration = st.selectbox(
    "Video ki duration",
    ["30 Seconds", "45 Seconds", "60 Seconds"]
)

if st.button("Generate Script"):

    if not topic.strip():
        st.warning("Pehle video ka topic likho.")

    else:
        try:
            client = genai.Client(
                api_key=os.environ["GEMINI_API_KEY"]
            )

            prompt = f"""
            Create an engaging YouTube video script.

            Topic: {topic}
            Language: {language}
            Duration: {duration}

            Requirements:
            - Start with an interesting hook.
            - Explain facts clearly.
            - Keep the audience engaged.
            - End with an interesting question.
            - Do not invent facts.
            """

            with st.spinner("Gemini AI script bana raha hai..."):

                response = client.models.generate_content(
                    model="gemini-3.5-flash-lite",
                    contents=prompt
                )

            st.success("Script successfully generated!")

            st.subheader("Your AI Generated Script")
            st.write(response.text)

        except Exception as e:
            st.error(f"Something went wrong: {e}")