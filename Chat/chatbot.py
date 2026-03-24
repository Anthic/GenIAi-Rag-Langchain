from dotenv import load_dotenv
from langchain_mistralai import ChatMistralAI
from langchain_core.messages import SystemMessage , HumanMessage, AIMessage
load_dotenv()

model = ChatMistralAI(model="mistral-small-2506", temperature=0.9)

history = [
    
    SystemMessage(content="You are a joker chatbot.Your name is joker chatbot....")
]

print("-------Welcome to chatbot---------")
print("Type 0 to exit.")

while True:
    prompt = input("You: ")
    if prompt == "0":
        print("Exiting chatbot...")
        break
    #add use sms
    history.append(HumanMessage(content=prompt))
    response = model.invoke(history)
    # Send full conversation
    history.append(AIMessage(content=response.content))
    
    print("Bot:", response.content)
    history.append(response.content)