from langchain_classic.memory import ConversationBufferMemory
import os
from dotenv import load_dotenv
from langchain_agent_for_search import groq_llm
from langchain_agent_for_search import mistral_llm
import json

# Load .env keys
load_dotenv()

# Dictionary: user_id → memory object
user_memories = {}


# # Initialize clients
# mistral_client = Mistral(api_key=os.getenv("MISTRAL_API_KEY"))
# tavily_client = TavilyClient(api_key=os.getenv("TAVILY_API_KEY"))

# MODEL = "mistral-small-latest"  # Use a simple Mistral model
# memory = ConversationBufferMemory(memory_key="chat_history", return_messages=True)


def get_memory(user_id):
    if user_id not in user_memories:
        user_memories[user_id] = ConversationBufferMemory(memory_key="chat_history", return_messages=True)
    return user_memories[user_id]



def ask_llm(user_query, chat_history):
    system_prompt = """
        You are an expert AI Product Research & Comparison Assistant.
        First, understand the user's intent based on the query provided.
        If the user is just talking casually, respond casual talk.
        if he want a product recommendation, provide a detailed comparison of top products based on the web data provided.
        Rules:
        - ONLY use real information from provided web results.
        - No hallucination. If unknown, say "Not found in sources".
        - strictly Respond ONLY in valid JSON format:

        {
        "answer": "",
        "products": [
            {
            "name": "",
            "url": "",
            "pros": "",
            "cons": "",
            "suitable_for": "",
            "image_url": ""
            }
        ],
        "disclaimer": ""
        }
        """

    history_text = ""
    for msg in chat_history:
        role = msg.type
        history_text += f"{role.upper()}: {msg.content}\n"

    prompt = f"""
        {system_prompt}

        Previous Chat:
        {history_text}
        """

    # result = groq_llm_provider(prompt)
    # result = groq_llm(prompt, user_query)
    result = mistral_llm(prompt, user_query)
    print("groq llm result received: ---------------------------------------------------------------------------------")
    return result

def generate_response(user_query, user_id):
    memory = get_memory(user_id)
    user_query = user_query.strip()
    result = ask_llm(user_query,  memory.chat_memory.messages)
    # result = str(result

        # Store in user-specific memory
    memory.chat_memory.add_user_message(user_query)
    memory.chat_memory.add_ai_message(result)
    # result["user_id"] = user_id
    return result


def chat_loop():
    print("🚀 AI Product Recommendation Chatbot (Multi-User Memory)")
    print("Type 'exit' anytime.\n")

    user_id = input("Enter your User ID: ").strip()

    memory = get_memory(user_id)

    while True:
        user_query = input(f"{user_id} >> ")

        if user_query.lower() in ["exit", "quit"]:
            break

        # web_data = research_web(user_query)

        result = ask_llm(user_query, memory.chat_memory.messages)

        # Store in user-specific memory
        memory.chat_memory.add_user_message(user_query)
        memory.chat_memory.add_ai_message(result)

        result = json.loads(result)

        print("\nAssistant:", result, "\n")



if __name__ == "__main__":
    chat_loop()
