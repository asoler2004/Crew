from crewai import Task
from agents import (
    voice_agent,
    vision_agent,
    facebook_copy_agent,
    linkedin_copy_agent,
    html_copy_agent,
    file_writer_agent
)

speech_transcription_task = Task(
    description= (
        "Captura el audio de la voz del usuario y genera una transcripción del pedido del usuario."
        "Interpreta correctamente las palabras que pueden ser principalmente en español con algunas palabras en inglés."
        "Corrige ruidos o errores del lenguaje para que el texto transcripto sea correcto desde el punto de vista semántico y sintáctico."        
        "Extrae e identifica: 1) ruta/nombre del archivo de imagen requerido, 2) Tono deseado para la publicación, 3) Red social de destino."
        "Si no puedes identificar estos tres campos, vuelve a iniciar la interacción con el usuario."
        "No inventes nuevo texto, sólo entrega una transcripción clara y estructurada."
        
    ),
    expected_output=(
        "Un texto con la transcripción de lo dicho por el usuario, estructurada con las siguientes claves: image_name, tone, social_network, full_transcription."
    ),
    agent=voice_agent
)

# text_to_speech_task = Task(
#     description= (
#         "Genera un archivo mp3 a partir de un texto y reprodúcelo."                
#     ),
#     expected_output=(
#         "Un archivo mp3 y su reproducción inmediata."
#     ),
#     agent=voice_agent
# )



caption_task = Task(
    description=(
        "Determina la imagen que el usuario desea a partir de la transcripción de la tarea anterior."
        "Busca la imagen con el nombre más similar al solicitado en la carpeta Imagenes, salvo que el usuario indique otro origen."
        "Ten en cuenta que el nombre de archivo puede tener mayúsculas y minúsculas."
        "Si no encuentras, pide al usuario que ingrese el path manualmente."
        "Analiza la imagen ubicada usando la herramienta de caption. "
        "Genera una descripción clara, breve y objetiva del contenido visual: qué se ve, colores "
        "dominantes, elementos principales y ambiente general. No inventes texto ni mensajes promocionales; "
        "solo describe lo que la imagen muestra."
    ),
    expected_output=(
        "Un párrafo corto (1 a 3 frases) que describa con precisión la imagen, en lenguaje natural."
    ),
    agent=vision_agent
)

facebook_copy_task = Task(
    description=(
        "Determina si la palabra 'Facebook' o similar se encuentra en la transcripción del pedido del usuario."
        "Si no encuentras esa palabra, delega la tarea en el agente Linkedin Copywriter."
        "Si el usuario solicitó Facebook, entonces haz lo siguiente: "
        "   A partir de la descripción de la imagen obtenida en la tarea anterior, genera un copy para "
        "   una publicación de Facebook.\n\n"
        "   Requisitos:\n"
        "   - Utiliza caracteres utf-8. "
        "   - Usa el tono que se encuentre especificado en la transcripción del pedido del usuario. Si no menciona el tono, usar Tono cercano, emocional y humano.\n"
        "   - Una frase gancho al inicio que llame la atención.\n"
        "   - Cuerpo breve (3 a 6 líneas) que conecte la imagen con una historia o beneficio.\n"
        "   - Un llamado a la acción claro al final.\n"
        "   - No uses hashtags.\n"
        "   - Puedes usar emojis, pero sin exagerar."
        "   - Incluye una vista de la imagen seleccionada al principio de la publicación."
    ),
    expected_output=(
        "En caso de figurar Facebook en la solicitud del usuario: Un solo texto listo para pegar como publicación de Facebook, sin encabezados adicionales."
    ),
    context=[speech_transcription_task,caption_task],

    agent=facebook_copy_agent
)

linkedin_copy_task = Task(
    description=(
        "Determina si la palabra 'linkedin' o similar se encuentra en la transcripción del pedido del usuario."
        "Si no encuentras esa palabra, delega la tarea en el agente Landing Page Copywriter."
        "Si el usuario solicitó Linkedin, entonces haz lo siguiente: "
        "    Usando la descripción de la imagen de la tarea anterior, redacta un post para LinkedIn.\n\n"
        "    Requisitos:\n"
        "    - Utiliza caracteres utf-8. "
        "    - Usa el tono que se encuentre especificado en la transcripción del pedido del usuario. Si no menciona el tono, usar Tono profesional, claro y orientado a aportar valor.\n"
        "    - Estructura de 2 o 3 párrafos cortos.\n"
        "    - Relaciona la imagen con un aprendizaje, reflexión o propuesta de valor (ej. liderazgo, "
        "      innovación, trabajo en equipo, calidad, experiencia del cliente).\n"
        "    - Termina con una pregunta que invite a comentar.\n"
        "    - Máximo 2 emojis si aportan, no recargues."
        "    - Incluye una vista de la imagen seleccionada al principio de la publicación."
    ),
    expected_output=(
        "En caso de figurar Linkedin en la solicitud del usuario: Un texto completo, listo para publicarse en LinkedIn, con formato de párrafos normales. De otro modo, entregar la misma salida que el agente de facebook."
    ),
    context=[speech_transcription_task, caption_task],
    agent=linkedin_copy_agent
)

html_copy_task = Task(
    description=(
        "Determina si la palabra 'html' se encuentra en la transcripción del pedido del usuario."
        "Si no es así, no hagas nada y deja actuar a los demás agentes."
        "Si el usuario solicitó html, entonces haz lo siguiente: "
        "   A partir de la descripción de la imagen de la tarea anterior, genera un bloque HTML listo para "
        "   insertar en una landing page o sección de producto.\n\n"
        "   Requisitos:\n"
        "   - Utiliza caracteres utf-8. "
        "   - Usa etiquetas simples: <h2> para el título principal, <p> para los párrafos y, si es útil, "
        "     una lista con <ul><li>.\n"
        "   - No incluyas etiquetas <html>, <head> ni <body>.\n"
        "   - El texto debe resaltar el valor o la propuesta principal que sugiere la imagen, con un enfoque "
        "     claro en beneficios para el lector.\n"
        "   - Mantén el HTML legible y bien indentado."
        "   - Incluye una vista de la imagen seleccionada al principio de la publicación."
    ),
    expected_output=(
        "En caso de figurar html en la solicitud del usuario: Un bloque HTML válido y legible, que pueda pegarse directamente en una landing. De otro modo entregar la misma salida que el agente anterior."
    ),
    context=[speech_transcription_task, caption_task],
    agent=html_copy_agent
)

file_saving_task = Task(
    description=(
        "Generar un documento html o markdown con charset utf-8 a partir de la imagen seleccionada y el contenido generado previamente por los demás agentes."
        "y almacenarlo en la carpeta Publicaciones del directorio actual en el sistema de archivos local."
    ),
    expected_output=(
        "Archivo html o md almacenado en la carpeta Publicaciones."
    ),
    context=[html_copy_task, facebook_copy_task, linkedin_copy_task],
    agent=file_writer_agent 
)