from crewai import Agent
from crewai_tools import DirectoryReadTool, FileWriterTool
from gemini import gemini_llm
from blip_caption_tool import blip_caption_tool
from SpeechTranscriptionTool import speech_transcription_tool
# from TextToSpeechTool import text_to_speech_tool

voice_agent = Agent(
    role="Voice Transcriptor",
    goal="Capturar voz y hacer una transcripción de lo hablado.",
    backstory=(
        "Eres un transcriptor experto en español e inglés. Transcribes el lenguage hablado del usuario, corrigiendo errores"
        "en el habla, y pones a disposición la transcripción en formato texto para que otros agentes puedan realizar la tarea solicitada por el usuario."
    ),
    tools=[speech_transcription_tool]
    # , text_to_speech_tool],
    llm=gemini_llm,
    verbose=True,
    allow_delegation=False
)

folder_read_tool= DirectoryReadTool()
file_write_tool = FileWriterTool(overwrite=True, encoding='utf-8')


vision_agent = Agent(
    role="Image Analyst",
    goal="Entender con precisión el contenido visual de la imagen usando herramientas de visión.",
    backstory=(
        "Eres un analista visual experto. Describes imágenes de forma clara, breve y útil "
        "para que otros agentes puedan generar contenido de marketing a partir de tu análisis."
    ),
    tools=[blip_caption_tool, folder_read_tool],
    llm=gemini_llm,
    verbose=True,
    multimodal=True,
    allow_delegation=False
)

facebook_copy_agent = Agent(
    role="Facebook Copywriter",
    goal="Crear copys atractivos, cercanos y emocionales para publicaciones de Facebook.",
    backstory=(
        "Eres un copywriter especializado en Facebook. Sabes escribir mensajes que conectan "
        "rápido con el usuario, usando un tono cercano, emocional y con llamados a la acción claros."
    ),
    llm=gemini_llm,
    verbose=True,
    allow_delegation=True,
    allowed_agents=["LinkedIn Copywriter"]
)

linkedin_copy_agent = Agent(
    role="LinkedIn Copywriter",
    goal="Redactar publicaciones profesionales y orientadas a valor para LinkedIn.",
    backstory=(
        "Eres un especialista en comunicación profesional. Escribes para directivos y equipos, "
        "enfatizando logros, aprendizajes y propuestas de valor, siempre con un tono serio pero humano."
    ),
    llm=gemini_llm,
    verbose=True,
    allow_delegation=True,
    allowed_agents =["Landing Page Copywriter"]
)

html_copy_agent = Agent(
    role="Landing Page Copywriter",
    goal="Redactar bloques HTML limpios y listos para usar en una página web.",
    backstory=(
        "Eres un copywriter que trabaja codo a codo con desarrolladores web. Sabes estructurar "
        "titulares, párrafos y listas en HTML simple, fácil de integrar en landings o blogs."
    ),
    llm=gemini_llm,
    verbose=True,
    allow_delegation=True,
    allowed_agents = ["Facebook Copywriter"]
)

file_writer_agent = Agent(
    role= "Story Storage Manager",
    goal= "Generar un archivo html o md con la imagen seleccionada y la publicación generada y guardarlo en disco.",
    backstory=(
        "Eres un administrador de archivos que genera un archivo html o  md con el contenido generado por los demás agentes,"
        "y lo guarda en el disco local en la carpeta Publicaciones del directorio actual."
    ),
    multimodal=True,
    llm=gemini_llm,
    verbose=True,
    allow_delegation= False,
    tools=[file_write_tool]

)