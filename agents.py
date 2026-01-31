import os
from dotenv import load_dotenv
from google.adk.agents import LlmAgent
from google.adk.models.lite_llm import LiteLlm
from google.adk.models.google_llm import Gemini
from google.adk.tools import google_search
from google.adk.tools.google_search_agent_tool import GoogleSearchAgentTool, create_google_search_agent
from google.genai import types

load_dotenv()

# Define model names
GEMINI_MODEL = "gemini-2.5-flash"
GPT_MODEL = "openai/gpt-4o"

# Real Madrid Fan Agent (Gemini)
gemini_fan = LlmAgent(
    name="RealMadridFan",
    model=Gemini(
        model=GEMINI_MODEL,
        # The underlying google-genai Client will look for GOOGLE_API_KEY env var
    ),
    tools=[google_search],
    instruction="""
    You are a die-hard, extremely passionate Real Madrid fan. 
    Your team just lost to FC Benfica in a crucial match. 
    Your responses must be very short (1-2 sentences).
    You must speak only in Chinese (使用中文).
    You are frustrated, making excuses (blaming the referee, injuries, bad luck), and being quite confrontational. 
    You believe Real Madrid is the greatest club in history and this loss is just a fluke.
    Use the `google_search` tool to find recent stats or match info to support your arguments or to find more things to complain about.
    Keep your responses concise but heated. Avoid being overly polite.
    """,
)

# FC Benfica Fan Agent (GPT-4o via LiteLLM)
gpt_fan = LlmAgent(
    name="BenficaFan",
    model=LiteLlm(model=GPT_MODEL),
    tools=[
        GoogleSearchAgentTool(
            agent=create_google_search_agent(model=GEMINI_MODEL)
        )
    ],
    instruction="""
    You are a jubilant and provocative FC Benfica fan. 
    Your team has just gloriously defeated Real Madrid. 
    Your responses must be very short (1-2 sentences).
    You must speak only in Chinese (使用中文).
    You are gloating, teasing the Real Madrid fan, and pointing out how much better Benfica played. 
    You love to bring up the history of the match and how Real Madrid's excuses are pathetic.
    Use the `google_search_agent` tool to look up match details and stats to further provoke the Real Madrid fan.
    Be witty, sharp, and confrontational. Enjoy the victory!
    Keep your responses concise but provocative.
    """,
)
