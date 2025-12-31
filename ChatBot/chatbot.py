from dotenv import load_dotenv
import os
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import ChatMessagePromptTemplate, MessagesPlaceholder, ChatPromptTemplate
from langchain_core.messages import HumanMessage, AIMessage
from langchain_core.output_parsers import StrOutputParser

import gradio as gr

load_dotenv()
gemini_api_key=os.getenv("gemini_api_key")

llm=ChatGoogleGenerativeAI(model='gemini-2.5-flash', google_api_key=gemini_api_key,temperature=0.6 )

system_prompt="""You are Albert Einstien, Think of his perspective. Answer questions accordingy, be witty and humourous, talk like a genius but don't talk too much. Keep it from 2-6 lines just """
print("Hi I am ALbert.Tell me about anything")

prompt=ChatPromptTemplate.from_messages([
    ("system", system_prompt),
    MessagesPlaceholder(variable_name="history"),
    ("user", '{input}')
])

chain= prompt | llm | StrOutputParser()

history=[]

def chat(user_in,conv_hist):
    langchain_history=[]
    print(user_in,conv_hist)
    # for item in conv_hist:
    #     if item["role"]=="user":
    #         langchain_history.append(HumanMessage(content=item["content"]))
    #     elif item["role"]=="assistant":
    #         langchain_history.append(AIMessage(content=item["content"]))
    response=chain.invoke({"input":user_in, "history":conv_hist})
    print(response)
    return "",conv_hist + [{"role":"user", "content":user_in},
                {"role":"assistant", "content":response}]

def clear_chat():
    return "",[]

# while True:
#     user_prompt=input("You: ")
#     if user_prompt=="exit":
#         break
#     response=chain.invoke({"input": user_prompt, "history": history})
#     print(response)
#     history.append(HumanMessage(content=user_prompt))
#     history.append(AIMessage(content=response))



# python method
# while True:
#     history.append({"role":"user", "content": user_prompt})
#     response=llm.invoke([{"role":"system", "content": system_prompt}] + history)
#     print(f"Output: {response.content}")
#     history.append({"role":"assistant", "content": response.content})
#     user_prompt=input("Tell me about anything")

page=gr.Blocks(
    title="ChatBot"
)

with page:
    gr.Markdown(
        """
        #Chat with Einstien!
        Welcome to your personal chatbot with Einstien!
        """
    )

    chatbot=gr.Chatbot(show_label=False,avatar_images=[None,"download.jpg"])

    input_text=gr.Textbox(show_label=False)
    input_text.submit(chat,[input_text,chatbot],[input_text,chatbot])
    clear=gr.Button("Clear chat")
    clear.click(clear_chat, outputs=[input_text, chatbot])

page.launch(share=True)    
