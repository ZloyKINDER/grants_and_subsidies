import os
import httpx
from dotenv import load_dotenv

load_dotenv()
api_key = os.getenv('API_KEY_PERPLEXITY')

# Set up the API endpoint and headers
url = "https://api.perplexity.ai/chat/completions"
headers = {
    "Authorization": f"Bearer {api_key}",  # Replace with your actual API key
    "Content-Type": "application/json"
}