
from llm import LLMmodel
from chat.chat_service import ChatService
from chat.conversation import Conversation
import os
from data.summarizer import chat_summarizer
from vector.vector_store import VectorStore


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
        conversation = chat.send_message(user_input)
    summarized = chat_summarizer.send_message(
        f"Summarize the following conversation in a concise manner:\n{conversation.get_messages()}")
    vector_store = VectorStore(path="data/chroma", dimensions=128)
    vector_store.add(memory_id="conversation_summary", text=summarized.get_messages())
    
