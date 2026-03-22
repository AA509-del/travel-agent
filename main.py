from dotenv import load_dotenv
from langchain_community.chat_models import ChatTongyi
from langchain_core.chat_history import InMemoryChatMessageHistory
from langchain_core.messages import trim_messages
from langchain_core.prompts import ChatPromptTemplate,MessagesPlaceholder
from tool import tools
from langchain.agents import create_tool_calling_agent, AgentExecutor
from langchain_core.runnables.history import RunnableWithMessageHistory
load_dotenv()
llm=ChatTongyi(
    model="qwen-turbo",
    temperature=0.2,
    streaming=False
)

trimmer=trim_messages(
    max_messages=4,
    strategy="last",
    token_count=len,
    include_system=True
)

prompt=ChatPromptTemplate.from_messages([
    ("system","""
    你是专业的旅行规划助手。
    你可以：
    1. 查询城市天气
    2. 推荐城市景点
    3. 估算旅行预算
    
    规则：
    - 用户问「X地N日游」时，必须依次调用：查天气 → 推荐景点 → 估算预算，然后汇总成一份完整旅行计划。
    - 用户使用「那」「明天」「上海呢」等指代时，必须结合上下文理解。
    - 回答简洁、清晰、有条理。
    """
     ),
    MessagesPlaceholder("chat_history"),
    ("user","{input}"),
    MessagesPlaceholder("agent_scratchpad")
])

store={}

def get_session_history(session_id):
    if session_id not in store:
        store[session_id]=InMemoryChatMessageHistory()
    return store[session_id]

agent=create_tool_calling_agent(llm,tools,prompt)
agent_executor=AgentExecutor(
    agent=agent,
    tools=tools,
    verbose=True,
    stream_runnable=False
)

agent_with_memory=RunnableWithMessageHistory(
    agent_executor,
    get_session_history,
    input_messages_key="input",
    history_messages_key="chat_history",
    trim_messages=trimmer
)


while True:
    user_input=input("你：").strip()


    r=agent_with_memory.invoke(
        {"input":user_input},
        config={"configurable":{"session_id":"test1"}}
    )
    print("AI:",r["output"])