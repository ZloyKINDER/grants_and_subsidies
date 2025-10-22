import datetime
import os
import json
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
user_promt = next(item["text"] for item in promt_collection if item["name"] == "test")

async def get_response() -> str:
    # Define the request payload
    payload = {
        "model": "sonar-pro",
        "messages": [
            {"role": "user", "content": user_promt}
        ]
    }

    async with httpx.AsyncClient(timeout=440.0) as client:
        resp = await client.post(url, headers=headers, json=payload)
        resp.raise_for_status()
        data = resp.json()
        print(datetime.datetime.now())

        save_raw_json(data)

        if "citations" in data:
            content = data["choices"][0]["message"]["content"]
            citations = data.get("citations", [])
            for i, link in enumerate(citations, start=1):
                content = content.replace(f"[{i}]", f"[{i}]({link})")
            return content
        else:
            return data["choices"][0]["message"]["content"]


def save_raw_json(resp_json, filename="../data/perplexity_raw.json"):
    with open(filename, "w", encoding="utf-8") as f:
        # ensure_ascii=False — чтобы кириллица не была \u043a\u043e\u0434\u0430\u043c\u0438
        json.dump(resp_json, f, ensure_ascii=False, indent=4)
    print(f"JSON сохранён в {filename}")


# if __name__ == "__main__":
#     results = asyncio.run(get_response())
#     print("Итоговый результат:", results)