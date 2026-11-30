from genai_material.p1_local_chat_assistant.app.chat import OpenAIChat
from genai_material.p1_local_chat_assistant.app.history import (
    add_user,
    add_assistant,
    get_messages
)

chat_obj = OpenAIChat()

print("Local Chat Assistant")
print("Type exit to quit")

while True:

    user_input = input("\nYou: ")

    if user_input.lower() == "exit":
        break

    add_user(user_input)

    reply = chat_obj.generate_reply(
        get_messages()
    )

    print("\nAssistant:")
    print(reply)

    add_assistant(reply)