from dotenv import load_dotenv
import os
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import ChatPromptTemplate,MessagesPlaceholder
from langchain_core.output_parsers import StrOutputParser
from langchain.tools import tool
from langchain.agents import create_openai_tools_agent, AgentExecutor
from langchain_core.messages import HumanMessage, AIMessage

from todoist_api_python.api import TodoistAPI
load_dotenv()

todo_list_api_key=os.getenv("todo_list_api_key")
gemini_api_key=os.getenv('gemini_api_key')
todoist=TodoistAPI(todo_list_api_key)


llm=ChatGoogleGenerativeAI(
    model='gemini-2.5-flash',
    google_api_key=gemini_api_key,
    temperature=0.3
)

system_prompt="You are a helpful assistant. You will help the user to add tasks . You also help to show all tasks"

prompt=ChatPromptTemplate([
    ("system",system_prompt),
    MessagesPlaceholder("history"),
    ("user", "{input}"),
    MessagesPlaceholder("agent_scratchpad")
])

@tool
def add_task(task):
    """
    This task basically adds the new task mentioned by the user to the already existing todo list. Use this only when the users asks to add a new task    
    """
    todoist.add_task(content=f"{task}")
    print(f"New task added: {task}")
@tool
def show_task():
    """
    Here are all the tasks
    This task basically shows the task already added by the user to the existing todo list. Use this only when the users asks to add or show the list    
    """
    page_iter=todoist.get_tasks()
    for i in page_iter:
        for y in i:
            print(y.content)

tools=[add_task,show_task]
# chatbot
#chatbot becomes an agent when a func is defined
# chain = prompt | llm | StrOutputParser()
# response=chain.invoke({"input":user_prompt})

agent=create_openai_tools_agent(llm,tools, prompt)
agent_executor=AgentExecutor(agent=agent, tools=tools, verbose=True)

history=[]
while True:
    user_prompt=input("Add a new prompt: ")
    response=agent_executor.invoke({"input":user_prompt, "history":history})
    print(response["output"])
    history.append(HumanMessage(content=user_prompt))
    history.append(AIMessage(content=response["output"]))


