from crewai import Agent
from gemini import gemini_llm
from SpeechTranscriptionTool import speech_transcription_tool

voice_agent = Agent(
    role="Voice Transcriptor",
    goal="Capturar voz y hacer una transcripción de lo hablado.",
    backstory=(
        "Eres un transcriptor experto en español e inglés. Transcribes el lenguage hablado del usuario, corrigiendo errores"
        "en el habla, y pones a disposición la transcripción en formato texto para que otros agentes puedan realizar la tarea solicitada por el usuario."
    ),
    tools=[speech_transcription_tool],
    llm=gemini_llm,
    verbose=True,
    allow_delegation=False
)

