"""RESPONSE GENERATION MODULE
"""

from openai import OpenAI
from genai_material.p1_local_chat_assistant.app.config import API_KEY, BASE_URL, MODEL_NAME
import json


class OpenAIChat:
    def __init__(self):
        self.client = OpenAI(
            base_url= BASE_URL,
            api_key=API_KEY,
        )


    def generate_reply(self, user_msg):
        response = self.client.chat.completions.create(
            model=MODEL_NAME,
            messages= user_msg
        )
        print(response.model_dump())
        return response.choices[0].message.content