import crewai
from crewai import Crew, Agent, Task, LLM, Process
import litserve as ls
from crewai_tools import FileReadTool, DirectoryReadTool, MCPServerAdapter #FireCrawlWebSearch, VectorDBSearchTool, 
from mcp import StdioServerParameters, Client
import os
from dotenv import load_dotenv
import google.generativeai as genai
import psycopg2
import subprocess




load_dotenv()
api_key = os.getenv('GEMINI_API_KEY')

print(api_key)
if not api_key:
    raise RuntimeError("Falta GEMINI_API_KEY en .env")
    api_key = input("GEMINI_API_KEY: ")
# Configurar Gemini
genai.configure(api_key=api_key)
gemini_model = genai.GenerativeModel("gemini-2.0-flash")

supabase_key = os.getenv('SUPABASE_SERVICE_ROLE_KEY')
print(supabase_key)

mcp_servers_json_supabase = {
      "command": "cmd",
      "args": [
        "/c",
        "npx",
        "-y",
        "@supabase/mcp-server-supabase@latest",
        "--access-token",
        f"{supabase_key}"
      ]
}

mcp_servers_json_supabasecrud = {
      "command": "cmd",
      "args": [
        "/c",
        "npx",
        "-y",
        "@supabase/mcp-server-postgrest@latest",
        "--apiUrl",
        "https://myufeyvpvvhupgnuqunm.supabase.co/rest/v1",
        "--apiKey",
        f"{supabase_key}",
        "--schema",
        "public"
      ]      
    }

supabase_mcp_params = [
    {'url': f"https://myufeyvpvvhupgnuqunm:{supabase_key}@aws-1-us-east-1.pooler.supabase.com:5432/postgres"},
    StdioServerParameters (
        command= "npx",
        args= [
        "/c",
        "npx",
        "-y",
        "@supabase/mcp-server-postgrest@latest",
        "--apiUrl",
        "https://myufeyvpvvhupgnuqunm.supabase.co/rest/v1",
        "--apiKey",
        f"{supabase_key}",
        "--schema",
        "public"
      ] ,
    ),
]
        
    
#     "env": {
#         "SUPABASE_URL": "https://myufeyvpvvhupgnuqunm.supabase.co",
#         "SUPABASE_SERVICE_ROLE_KEY": supabase_key
#     }
# }]

# server_params = {
#     "url": "https://mcp.supabase.com/mcp?project_ref=myufeyvpvvhupgnuqunm", # Replace with your actual SSE server URL
#     "transport": "sse" 
# }

server_params = {
    "url": "https://mcp.supabase.com/mcp?project_ref=myufeyvpvvhupgnuqunm", # Replace with your actual SSE server URL
    "transport": "sse" 
}



class AgenticStoryBuilder(ls.LitAPI):
    def setup(self,device):
        llm= LLM(model=gemini_model,temperature=0)
        community_manager_agent = Agent(
            role="Community Manager",
            goal="Search for visual content in the local filesystem and the internet to satisfy the user's query.",
            backstory="""You are an experienced community manager that searches and selects
                        adequate content for the user's visual stories using available sources. """,
            tools= [FirecrawlWebSearch,VectorDBSearchTool, FileReadTool, DirectoryReadTool, ClipTool],
            llm=llm            
            )
        community_manager_task = Task(
            description="Search for visual content about: {query}",
            agent= community_manager_agent
        )    

        database_manager_agent = Agent(role="Database Manager",
            goal="Perform CRUD operations in the AutoStoryBuilder Supabase Project where the user's stories are storaged.",
            backstory="""You are an experienced database manager that can retrieve and save the user stories
                        from the supabase database. """,
            mcps = [
                "https://mcp.supabase.com/mcp?project_ref=myufeyvpvvhupgnuqunm"     f"https://myufeyvpvvhupgnuqunm:{supabase_key}@aws-1-us-east-1.pooler.supabase.com:5432/postgres"
             ],
            tools= [FileReadTool, DirectoryReadTool],
            # FirecrawlWebSearch,VectorDBSearchTool, , ClipTool
            llm=llm            
            )
        database_manager_task = Task(
            description="Perform the database operation according to: {query}",
            agent= database_manager_agent
        )    

if __name__ == "__main__":
    process = subprocess.Popen(mcp_servers_json.get("command"))
    # with MCPServerAdapter(supabase_mcp_params) as tools:
    #     print( [tool.name for tool in tools])