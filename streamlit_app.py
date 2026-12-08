import speech_recognition as sr
from io import BytesIO
import logging
import os
from gtts import gTTS
import google.generativeai as genai
import streamlit as st


# This is Logger for the application
LOG_DIR = "logs"
LOG_FILE_NAME = "application.log"

os.makedirs(LOG_DIR, exist_ok=True)

log_path = os.path.join(LOG_DIR,LOG_FILE_NAME)

logging.basicConfig(
    filename=log_path,
    format = "[ %(asctime)s ] %(name)s - %(levelname)s - %(message)s",
    level= logging.INFO
)



def takeCommand():
    """This function takes command & recognize

    Returns:
        text as query
    """
    r = sr.Recognizer()
    with sr.Microphone() as source:
        print("Listening...")
        r.pause_threshold = 1
        audio = r.listen(source)

    try:
        print("Recognizing...")
        query = r.recognize_google(audio,language="en-in")
        print(f"User said: {query}\n")
    except Exception as e:
        logging.info(e)
        print("Say that again please")
        return "None"
    return query



def text_to_speech(text):
    ttx = gTTS(text=text, lang="en")
    audio = BytesIO()
    ttx.write_to_fp(audio)
    return audio.getvalue()


def gemini_model(user_input):
    genai.configure(api_key=os.environ["GEMINI_API_KEY"])
    model = genai.GenerativeModel('gemini-2.5-flash')
    response = model.generate_content(user_input)
    results = response.text
    return results



def main():
    st.title("Multilingual AI Assistant")

    if st.button("Ask me anything!"):
        with st.spinner("Listening..."):
            if not os.environ.get("GEMINI_API_KEY"):
                st.error("Set the GEMINI_API_KEY environment variable and restart Streamlit.")
                st.stop()
            text = takeCommand()
            if text == "None":
                st.warning("Speech could not be recognized. Try again.")
                st.stop()
            response = gemini_model(text)
            audio_bytes = text_to_speech(response)
            st.text_area(label="Response:", value=response, height=350)
            st.audio(audio_bytes, format='audio/mp3')
            st.download_button(label="Download Speech",
                                data=audio_bytes,
                                file_name="speech.mp3",
                                mime="audio/mp3")




main()




