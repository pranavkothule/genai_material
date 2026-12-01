

def build_messages(rows):

    messages = [
        {
            "role": "system",
            "content": "You are a helpful assistant."
        }
    ]

    for role, content in rows:

        messages.append(
            {
                "role": role,
                "content": content
            }
        )

    return messages