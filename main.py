
from llm import LLMmodel
from chat.chat_service import ChatService
from chat.conversation import Conversation


model = LLMmodel(model_name="local")

conversation = Conversation(
    system_prompt="""You are a assistant.""")

chat = ChatService(
    model=model,
    conversation=conversation,
    max_tokens=5000
)


if __name__ == "__main__":
    while True:
        user_input = input("User: ")
        if user_input.lower() in ["exit", "quit"]:
            print("Exiting the chat.")
            break
        response = chat.send_message(user_input)
