
from google.adk.agents import Agent
from google.genai import types
from google.adk.runners import InMemoryRunner, Runner
from google.adk.sessions import InMemorySessionService
from google.adk.tools import google_search
import os
import asyncio
os.environ["GOOGLE_API_KEY"]="AIzaSyDmMrmJLX8zw3HGgJlhUyQwlFbNIUYu50o"

retry_config = types.HttpRetryOptions(
    attempts=5,
    exp_base=7,
    initial_delay=1,
    http_status_codes=[429, 500, 503, 504]
    )
    
async def my_demo_agent(input_text):
    my_agent=Agent(
    name="my_first_agent",
    model="gemini-2.5-flash-lite",
    #retry_options=retry_config,
    description="your are my share market agent",
    instruction="""
        *you are share market analyse, give it in html format string*
        1.give the top share values in html table format along with perfect css string
        2 give the analysys detalis inside the html format along with beautiful css with bullatins 
        3. return result must be in html content 
        """,
    tools=[google_search,]
    )
    result=InMemoryRunner(agent=my_agent)
    response = await result.run_debug(input_text)
    return response
async def my_chat_agent(input_text):
    my_agent=Agent(
    name="my_first_agent_chat",
    model="gemini-2.5-flash-lite",
    #retry_options=retry_config,
    description="your are chat agent",
    instruction="""
        1.chat with user with funny
        2.get their interest using their input pormpt
        3. chat witb their acourdingly their mindset 
        4.chat must be short and sweet within 4 to 10 words
        """,
    tools=[google_search,]
    )
    result=InMemoryRunner(agent=my_agent)
    response = await result.run_debug(input_text)
    return response
  
#getting corotine object to real value 
def agent_result(input_text):
  result = asyncio.run(input_text)
  return result[0].content.parts[0].text

