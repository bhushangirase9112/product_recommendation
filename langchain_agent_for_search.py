from langchain.agents import create_agent
# from langchain_mistralai import ChatMistralAI
from langchain_mistralai import ChatMistralAI
from tavily import TavilyClient
import os
from dotenv import load_dotenv
from langchain.tools import tool

from langchain_groq import ChatGroq

load_dotenv()
os.environ["TAVILY_API_KEY"] = os.getenv("TAVILY_API_KEY")
os.environ["MISTRAL_API_KEY"] = os.getenv("MISTRAL_API_KEY")

tavily_client = TavilyClient(api_key=os.getenv("TAVILY_API_KEY"))

@tool
def research_web(query: str) -> dict:
    """Search the web using Tavily.
    
    Args:
        query: The search query string
    """
    return tavily_client.search(
        query=query,
        max_results=1,
        include_images=True,
        include_answer=True
    )


def mistral_llm(prompt, user_query):

    # Create agent with Mistral model

    # Enhance prompt to guide research_web tool usage
    enhanced_prompt = f"""
    {prompt}

    When you need to call the research_web tool, always reformulate the user's request into a clear, specific product search query. 
    Include product type, use-case, and relevant keywords. 
    For example, if the user asks for 'hair fall products,' use a query like 'best hair fall treatment products 2025' or 'top dermatologist recommended hair growth serums.'
    """

    agent = create_agent(
        model=ChatMistralAI(model="mistral-large-latest"),
        tools=[research_web],
        system_prompt=enhanced_prompt,
    )

    result = agent.invoke({"messages": [{"role": "user", "content": f"{user_query}"}]})
    print("-------------------------------------------------------------------------------------------------------------------")
    print(result)
    print("--------------------------------------------------------")
    print(result["messages"][-1].content)
    print("--------------------------------------------------------")
     # Try to extract JSON from LLM output (strip code block markers if present)
    result = result["messages"][-1].content
    import re
    # Remove code block markers if present
    # match = re.search(r"```json\\s*(.*?)```", json_str, re.DOTALL)
    # if match:
    #     json_str = match.group(1)
    # else:
    #     # Try generic code block
    #     match = re.search(r"```\\s*(.*?)```", json_str, re.DOTALL)
    #     if match:
    #         json_str = match.group(1)
    clean = re.sub(r"```(?:json)?", "", result).strip()
    json_str = clean.strip()

    print("Extracted JSON string:")
    print(json_str)
    

    return json_str




def groq_llm(prompt, user_query):

    # Create agent with Groq model
    # Enhance prompt to guide research_web tool usage
    enhanced_prompt = f"""
    {prompt}

    When you need to call the research_web tool, always reformulate the user's request into a clear, specific product search query. 
    Include product type, use-case, and relevant keywords. 
    For example, if the user asks for 'hair fall products,' use a query like 'best hair fall treatment products 2025' or 'top dermatologist recommended hair growth serums.'
    """

    agent = create_agent(
        model=ChatGroq(model="openai/gpt-oss-20b"),
        tools=[research_web],
        system_prompt=enhanced_prompt,
    )
    # Run the agent
    result = agent.invoke({"messages": [{"role": "user", "content": f"{user_query}"}]})

    print("-------------------------------------------------------------------------------------------------------------------")
    print(result["messages"][-1].content)
    return result["messages"][-1].content