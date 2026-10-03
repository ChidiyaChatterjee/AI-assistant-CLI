import os
from dotenv import load_dotenv
load_dotenv()
API_KEY = os.getenv("API_KEY")
if not API_KEY:
    raise ValueError("API_KEY is not set .")
MODEL_NAME = os.getenv("MODEL_NAME", "gemini-3.6-flash")
APP_NAME="Chibi"
  # Name of the AI assistant

# config.py
# │
# ├── assistant name
# ├── model name
# ├── API configuration
# ├── temperature
# └── other application settings