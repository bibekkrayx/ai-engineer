import os

from langchain.agents import create_agent
from langchain.tools import tool

agent = create_agent(model=os.environ.get("OPENAI_MODEL"))