# Product Recommendation Chatbot

This project is a product recommendation chatbot built using Python, FastAPI, and LangChain. It leverages LLMs (Large Language Models) to provide intelligent product recommendations based on user queries.

## Features
- Chatbot interface for product recommendations
- Integration with LangChain and LLMs
- FastAPI backend for serving the chatbot
- Simple HTML frontend (`chatbot.html`)

## Project Structure
```
app.py                    # FastAPI app entry point
chatbot.html              # Frontend for chatbot interaction
langchain_agent_for_search.py  # LangChain agent logic for search
llm_and_tool.py           # LLM and tool configuration
requirements.txt          # Python dependencies
myenv/                    # Python virtual environment (not tracked in git)
```

## Setup Instructions

### 1. Clone the Repository
```bash
git clone https://github.com/bhushangirase9112/product_recommendation.git
cd product_recommendation
```

### 2. Create and Activate Virtual Environment
```bash
python -m venv myenv
myenv\Scripts\activate  # On Windows
# source myenv/bin/activate  # On macOS/Linux
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Run the Application
```bash
uvicorn app:app --reload
```

The FastAPI server will start, usually at `http://127.0.0.1:8000`.

### 5. Access the Chatbot
Open `chatbot.html` in your browser to interact with the chatbot.

## Customization
- Modify `langchain_agent_for_search.py` and `llm_and_tool.py` to change the LLM or agent logic.
- Update `chatbot.html` for UI changes.

## License
This project is licensed under the MIT License.

## Environment Variables (.env)

This project requires a `.env` file in the root directory to store API keys and other sensitive information. The `.env` file is used to configure access to external services such as Tavily and Mistral.

### Example `.env` file
```
TAVILY_API_KEY=your_tavily_api_key_here
MISTRAL_API_KEY=your_mistral_api_key_here
GROQ_API_KEY=your_groq_api_key_here
```

- Replace the values with your actual API keys.
- The application uses the `python-dotenv` package to load these variables automatically.
- **Do not commit your `.env` file to version control.**

The environment variables are loaded in `langchain_agent_for_search.py` and `llm_and_tool.py` using:
```python
from dotenv import load_dotenv
load_dotenv()
```

You can access the variables in your code with:
```python
import os
api_key = os.getenv("TAVILY_API_KEY")
```
