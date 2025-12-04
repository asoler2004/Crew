from crewai import Agent, Task, Crew, Process, LLM
from crewai.tools import BaseTool
from crewai_tools import MCPServerAdapter
import json
from typing import Type
from pydantic import BaseModel, Field
import os
from dotenv import load_dotenv
# import agentops
from mcp import StdioServerParameters



# Load environment variables
load_dotenv()
os.getenv('GEMINI_API_KEY')
print(api_key)

if not api_key:
    raise RuntimeError("GEMINI_API_KEY missing in .env")

# Configure Gemini for CrewAI
os.environ["GOOGLE_API_KEY"] = api_key
# agentops_key = os.getenv('AGENTOPS_API_KEY')

# agentops.init(
#     api_key= agentops_key,
#     tags=['crewai']
# )


# llm = LLM(model="gemini/gemini-2.0-flash", temperature=0)


llm = LLM(
    model="gemini-2.0-flash",
    api_key=api_key,
    temperature=0.0
)

# supabasecrud_mcp_args = [
#     # "/c",
#     # "npx",
#     "-y",
#     "@supabase/mcp-server-postgrest@latest",
#     "--apiUrl",
#     "https://myufeyvpvvhupgnuqunm.supabase.co/rest/v1",
#     "--apiKey",
#     "secret key",
#     "--schema",
#     "public"
# ]

# supabasecrud_server_params = StdioServerParameters(
#     command= 'cmd',
#     args = ["supabasecrud"],
# )

# supabasecrud_tool_adapter = MCPServerAdapter(
#     command = supabasecrud_mcp_command,
#     # transport = 'stdio'
# # )

# with MCPServerAdapter(supabasecrud_server_params) as tools:
#     print(f"Tools: {[tool.name for tool in tools]}")

# supabasecrud_tools = supabasecrud_tool_adapter.get_tools()

# print(supabasecrud_tools)


# supabase_mcp_command = [
#     # "/c",    
#     # "npx",
#     "-y",
#     "@supabase/mcp-server-supabase@latest",
#     "--access-token",
#     "sb_secret"
# ]

# supabase_tool_adapter = MCPServerAdapter(
#     command = supabase_mcp_command,
#     transport = 'stdio'
# )

# supabase_tools = supabase_tool_adapter.get_tools()

# print(supabase_tools)

class QuerySupabaseInput(BaseModel):
    """Input schema for Supabase query tool."""
    path: str = Field(..., description="The endpoint path (e.g., '/stories' or '/stories?id=eq.1')")
    method: str = Field(default="GET", description="HTTP method: GET, POST, PATCH, DELETE")
    body: dict = Field(default=None, description="Request payload for POST/PATCH requests")

# class QuerySupabaseTool(BaseTool):
#     name: str = "query_supabase"
#     description: str = "Performs HTTP requests to the Supabase PostgREST server via MCP"
#     args_schema: Type[BaseModel] = QuerySupabaseInput
    
#     def _run(self, path: str, method: str = "GET", body: dict = None) -> str:
#         """Execute the tool."""
#         mcp_params = {
#             "command": "node",
#             "args": ["MCPserver.js"]
#         }
        
#         try:
#             with MCPServerAdapter(mcp_params) as tools:
#                 # Find the PostgREST tool from available tools
#                 postgrest_tool = None
#                 for tool in tools:
#                     if "postgrest" in tool.name.lower() or "request" in tool.name.lower():
#                         postgrest_tool = tool
#                         break
                
#                 if not postgrest_tool:
#                     return json.dumps({"error": "PostgREST tool not found in MCP server"})
                
#                 # Prepare the request parameters
#                 request_params = {
#                     "method": method.upper(),
#                     "path": path
#                 }
                
#                 if body and method.upper() in ["POST", "PATCH", "PUT"]:
#                     request_params["body"] = body
                
#                 # Execute the MCP tool
#                 response = postgrest_tool.invoke(request_params)
#                 return json.dumps(response) if isinstance(response, dict) else str(response)
                
#         except Exception as e:
#             return json.dumps({"error": f"MCP connection failed: {str(e)}"})

# class GetStoriesInput(BaseModel):
#     """Input schema for getting stories."""
#     pass

# class GetStoriesTool(BaseTool):
#     name: str = "get_stories"
#     description: str = "Retrieve all stories from the stories table"
#     args_schema: Type[BaseModel] = GetStoriesInput
    
#     def _run(self) -> str:
#         """Execute the tool."""
#         mcp_params = {
#             "command": "node",
#             "args": ["MCPserver.js"]
#         }
        
#         try:
#             with MCPServerAdapter(mcp_params) as tools:
#                 # Find the PostgREST tool from available tools
#                 postgrest_tool = None
#                 for tool in tools:
#                     if "postgrest" in tool.name.lower() or "request" in tool.name.lower():
#                         postgrest_tool = tool
#                         break
                
#                 if not postgrest_tool:
#                     return json.dumps({"error": "PostgREST tool not found in MCP server"})
                
#                 # Execute the MCP tool for getting stories
#                 response = postgrest_tool.invoke({
#                     "method": "GET",
#                     "path": "/stories"
#                 })
#                 return json.dumps(response) if isinstance(response, dict) else str(response)
                
#         except Exception as e:
#             return json.dumps({"error": f"MCP connection failed: {str(e)}"})
# # Initialize tools
# query_supabase_tool = QuerySupabaseTool()
# get_stories_tool = GetStoriesTool()

database_manager_agent = Agent(
    role="Database Manager",
    goal="Perform CRUD operations in the AutoStoryBuilder Supabase Project where the user's stories are storaged.",
    backstory="You are an experienced database manager that can retrieve and save the user stories from the supabase database using the PostgRest MCP server.",
    tools=[supabasecrud_tools, supabase_tools],
    verbose=True,
    llm=llm,
    allow_delegation= False            
)

database_manager_task = Task(
    description="Retrieve the titles of all the stories stored in the 'stories' table in Supabase.",
    agent=database_manager_agent,
    expected_output="A JSON array of stories' titles"
)    

crew = Crew(
    agents=[database_manager_agent],
    tasks=[database_manager_task],
    process=Process.sequential,
    verbose=2   #similar to verbose=True, showing the most detailed output
)

if __name__ == "__main__":
    result = crew.kickoff()
    print(result)


