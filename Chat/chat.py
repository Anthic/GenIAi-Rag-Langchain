from dotenv import load_dotenv
from langchain.chat_models import init_chat_model

load_dotenv()

model = init_chat_model(
"groq/compound-mini", model_provider="groq"
)

response = model.invoke("What is the capital of Bangladesh?")
print(response.content)