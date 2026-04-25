from dotenv import load_dotenv
import os
from langchain.chat_models import init_chat_model

# Load environment variables from .env
load_dotenv()

# Read API settings
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
OPENAI_BASE_URL = os.getenv("OPENAI_BASE_URL")

# Initialize the language model
llm = init_chat_model(
    model="gpt-4o-mini",
    model_provider="openai",
    api_key=OPENAI_API_KEY,
    base_url=OPENAI_BASE_URL
)