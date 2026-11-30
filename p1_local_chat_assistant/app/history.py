messages = [
    {
        "role": "system",
        "content": "You are a helpful assistant."
    }
]

def add_user(content):
    messages.append(
        {
            "role": "user",
            "content": content
        }
    )


def add_assistant(content):
    messages.append(
        {
            "role": "assistant",
            "content": content
        }
    )


def get_messages():
    return messages