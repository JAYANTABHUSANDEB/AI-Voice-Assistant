# JARVIS AI Voice Assistant

A Windows voice-command assistant and a local Streamlit demo that answers spoken questions with Gemini and reads its responses aloud.

![JARVIS voice assistant architecture](architecture.webp)

## Run the Windows command-line assistant

In an activated Python virtual environment, run:

```powershell
python -m pip install -r requirements.txt
python main.py
```

Try “what time is it,” “open calculator,” “play music,” or “exit.” Music playback uses the bundled tracks. The command-line assistant uses Windows speech and app-launch features.

## Run the Streamlit assistant

Set `GEMINI_API_KEY` in the environment of the terminal that will launch the app, then run:

```powershell
python -m pip install -r requirements-streamlit.txt
python -m streamlit run streamlit_app.py
```

Run Streamlit on the machine with the microphone. The current recognizer and speech output use English. The app displays the reply and offers MP3 playback and download. Listen to the supplied [speech example](speech.mp3).

See the [project report](project_draft.md) for the design and [packaging notes](guide.txt) for the CLI build commands.
