"""RESPONSE GENERATION MODULE
"""

from openai import OpenAI
from app.config import API_KEY, BASE_URL, MODEL_NAME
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
            messages= user_msg,
            temperature=0,
        )

        # # TEST
        # with open("p2_response.txt", "w") as fp:
        #     fp.write(str(response))

        return response.choices[0].message.content


    def generate_stream_reply(self, user_msg):
        response = self.client.chat.completions.create(
            model=MODEL_NAME,
            messages= user_msg,
            stream=True,
            temperature=1.5,
            stream_options={"include_usage": True}
        )

        for chunk in response:
            if chunk.choices:
                delta = chunk.choices[0].delta.content

                if delta:
                    yield delta
            if chunk.usage:
                usage = chunk.usage
                if usage:
                    yield f"\nusage: {usage.completion_tokens=}, {usage.prompt_tokens=}, {usage.total_tokens=}\n"
