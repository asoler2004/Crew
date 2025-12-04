from crewai import Crew, Process
from agents import (
    voice_agent,
    vision_agent,
    facebook_copy_agent,
    linkedin_copy_agent,
    html_copy_agent,
    file_writer_agent
)
from tasks import (
    speech_transcription_task,
    caption_task,
    facebook_copy_task,
    linkedin_copy_task,
    html_copy_task,
    file_saving_task
)
import os
import agentops
from dotenv import load_dotenv

print("antes de dotenv")
load_dotenv()
print("despues de dotenv")
agentops_key = "6e4be58e-3d01-4919-9f82-83a5a9fcd302"
# os.getenv('AGENTOPS_API_KEY')
print("antes de agentops.init")
agentops.init(
    api_key= agentops_key,
    tags=['crewai']
)

print("despues de agentops.init")

def build_crew_for_channel() -> Crew:
    # channel = channel.lower()

    agents = [voice_agent, vision_agent, facebook_copy_agent, linkedin_copy_agent, html_copy_agent, file_writer_agent]
    tasks = [speech_transcription_task,caption_task, facebook_copy_task, linkedin_copy_task, html_copy_task, file_saving_task]
# ,text_to_speech_task
    # if channel == "facebook":
    #     agents.append(facebook_copy_agent)
    #     tasks.append(facebook_copy_task)

    # elif channel == "linkedin":
    #     agents.append(linkedin_copy_agent)
    #     tasks.append(linkedin_copy_task)

    # elif channel == "html":
    #     agents.append(html_copy_agent)
    #     tasks.append(html_copy_task)

    # else:
    #     raise ValueError("Canal no válido. Usa: facebook, linkedin o html")

    return Crew(
        agents=agents,
        tasks=tasks,
        process=Process.sequential,
        verbose=False
    )

def generate_post():
    print("entrando a generate_post")
    crew = build_crew_for_channel()
    print("crew creada.....")
    result = crew.kickoff()
    print("\n=== RESULTADO FINAL ===\n")
    print(result)
    return result


if __name__ == "__main__":
    # Cambia esto por la ruta de tu imagen
    # image_path = "img2.jpg"
    # channel = "linkedin"  # o "linkedin" o "html"

    posteo = generate_post()
    print(posteo.raw)
    # input_args = {
    #     'filename': 'publicacion.md',
    #     'content' : posteo.raw,        
    # }
    # # file_write_tool._run(** input_args)
