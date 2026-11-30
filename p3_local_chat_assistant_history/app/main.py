import bootstrap

from app.chat import OpenAIChat

from database import create_tables
from history_manager import HistoryManager
from prompt_builder import build_messages


create_tables()

history = HistoryManager()

print("\n=== Existing Conversations ===")

conversations = history.list_conversations()

if conversations:

    for conv_id, title in conversations:
        print(f"{conv_id}. {title}")

else:
    print("No conversations found.")


print("\n1. Create New Chat")
print("2. Continue Existing Chat")

choice = input("\nSelect option: ")


if choice == "1":

    title = input("Chat title: ")

    conversation_id = history.create_conversation(
        title
    )

else:

    conversation_id = int(
        input("Enter Conversation ID: ")
    )


chat_obj = OpenAIChat()

print("\nLocal Chat Assistant")
print("Type exit to quit")


while True:

    user_input = input("\nYou: ")

    if user_input.lower() == "exit":
        break

    history.save_message(
        conversation_id,
        "user",
        user_input
    )

    rows = history.load_messages(
        conversation_id
    )

    messages = build_messages(rows)

    print("\nAssistant: ", end="")

    response_text = ""

    for token in chat_obj.generate_stream_reply(
        messages
    ):
        response_text += token
        print(
            token,
            end="",
            flush=True
        )

    print()

    history.save_message(
        conversation_id,
        "assistant",
        response_text
    )