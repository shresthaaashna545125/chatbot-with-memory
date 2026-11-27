
from chat.message import Message


class Conversation:
    def __init__(self, system_prompt="You are a helpful assistant."):
        self.messages = [
            Message("system", system_prompt)
        ]

    def add_message(self, role, content):
        message = Message(role, content)
        self.messages.append(message)
        return message

    def get_messages(self):
        return [message.to_dict() for message in self.messages]

    def clear(self):
        system_message = self.messages[0]
        self.messages = [system_message]
