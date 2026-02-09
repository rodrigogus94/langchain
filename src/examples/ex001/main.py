from langchain.chat_models import init_chat_model
from rich import print

llm = init_chat_model("google_genai:gemini-2.5-flash")
#llm = init_chat_model("ollama:gpt-oss:120b")

response = llm.invoke("Olá, como você está?")

print(response)
