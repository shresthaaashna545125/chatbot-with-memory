from llm import LLMmodel
from chat.chat_service import ChatService
from chat.conversation import Conversation
model = LLMmodel(model_name="local")
summarizer_conversation = Conversation(
    system_prompt="""You are a assistant that summarizes conversations in such format that it can be used to remember the conversation in a concise manner.
    The summary should be in a format that can be used to remember the conversation in a concise
    it should follow the following format:
    id: <unique_id>
    summary: <summary of the conversation>
""")
chat_summarizer = ChatService(
    model=model,
    conversation=summarizer_conversation,
    max_tokens=5000
)