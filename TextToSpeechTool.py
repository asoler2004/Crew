from crewai.tools import BaseTool
# import playsound
import os
from gtts import gTTS

MP3_OUTPUT_FILENAME = "output.mp3"

class TextToSpeechTool(BaseTool):
    name: str = "Text To Speech Tool"
    description: str = (
        "Genera archivo mp3 de audio a partir del texto y lo reproduce."
    )

    def _run(self) -> str:
        """
            Devuelve → audio del texto.
        """
        def generate_audio(filename=MP3_OUTPUT_FILENAME, text= 'Hola Bienvenido Soy el asistente de historias'):
            tts = gTTS(text=text,lang='es',tld='com.mx')
            tts.save(MP3_OUTPUT_FILENAME)
            # playsound(MP3_OUTPUT_FILENAME)
            return MP3_OUTPUT_FILENAME


# Instancia lista para usar en los agentes
text_to_speech_tool = TextToSpeechTool()