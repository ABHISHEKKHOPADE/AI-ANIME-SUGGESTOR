import os
from dotenv import load_dotenv

load_dotenv()

## as in .env groq api is env variable so we will fetch it from there and make it locally available here.
GROQ_API_KEY=os.getenv("GROQ_API_KEY")
MODEL_NAME="llama-3.1-8b-instant"  ## model name for groq api
