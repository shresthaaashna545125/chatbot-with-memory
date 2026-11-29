
from chat.conversation import Conversation


class ChatService:
    def __init__(self, model, conversation=None, max_tokens=5000):
        self.model = model
        self.conversation = conversation or Conversation()
        self.max_tokens = max_tokens

    def send_message(self, input_text):
        self.conversation.add_message("user", input_text)

        messages = self.conversation.get_messages()

        response = self.model.generate_response(
            messages,
            max_tokens=self.max_tokens
        )

        response_chunks = []

        for chunk in response:
            response_chunks.append(chunk)
            print(chunk, end="", flush=True)

        print()

        response_text = "".join(response_chunks)

        self.conversation.add_message("assistant", response_text)

        return self.conversation
