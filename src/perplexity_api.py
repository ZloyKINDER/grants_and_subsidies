import os
import httpx
from dotenv import load_dotenv

from src.utils import load_json_data

import asyncio

load_dotenv()
api_key = os.getenv('API_KEY_PERPLEXITY')

# Set up the API endpoint and headers
url = "https://api.perplexity.ai/chat/completions"
headers = {
    "Authorization": f"Bearer {api_key}",  # Replace with your actual API key
    "Content-Type": "application/json"
}

promt_collection = load_json_data("../config/promt_collection.json")
user_promt = next(item["text"] for item in promt_collection if item["name"] == "user")

async def get_response() -> str:
    # Define the request payload
    payload = {
        "model": "sonar-pro",
        "messages": [
            {"role": "user", "content": user_promt}
        ]
    }

    async with httpx.AsyncClient(timeout=240.0) as client:  # увеличим таймаут
        resp = await client.post(url, headers=headers, json=payload)
        resp.raise_for_status()
        data = resp.json()
        #print(resp.json())


        if "citations" in data:
            content = data["choices"][0]["message"]["content"]
            citations = data.get("citations", [])
            for i, link in enumerate(citations, start=1):
                content = content.replace(f"[{i}]", f"[{i}]({link})")
            print(content)
        else:
            print(data)


        #response = resp.json()["choices"][0]["message"]["content"]

        return "Найс"




if __name__ == "__main__":
    results = asyncio.run(get_response())
    print("Итоговый результат:", results)