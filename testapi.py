# Reading API keys from .env.local file

import os
import openai
from dotenv import load_dotenv
from openai.types import ChatModel
from typing import Union


# Load environment variables from .env.local file
load_dotenv('.env.local')
# Accessing the API keys
API_KEY = os.getenv('API_KEY')
PROJECT_END_POINT = os.getenv('PROJECT_END_POINT')
AZURE_OPENAI_ENDPOINT = os.getenv('AZURE_OPENAI_ENDPOINT')
AZURE_FOUNDRY_MODEL:Union[str,ChatModel,None] = os.getenv('AZURE_FOUNDRY_MODEL')

client = openai.OpenAI(base_url=AZURE_OPENAI_ENDPOINT, api_key=API_KEY)

completion = client.chat.completions.create(
    model=AZURE_FOUNDRY_MODEL,
    messages=[
        {
            "role": "user",
            "content": "How many r's in word Strawberry?",
        }
    ],
)

print(completion.choices[0].message)
