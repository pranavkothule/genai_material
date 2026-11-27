from genai_material.p2_local_chat_assistant_steaming.app.chat import OpenAIChat
from genai_material.p2_local_chat_assistant_steaming.app.history import (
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

    print("\nAssistant:")
    response_text = ""
    for token in chat_obj.generate_stream_reply(Ar 
        get_messages()
    ):
        response_text += token
        print(token, end="", flush=True)
        

    add_assistant(response_text)