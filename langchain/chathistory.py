# from langchain_core.chat_history import InMemoryChatMessageHistory
# from langchain_core.messages import trim_messages
# from langchain_core.output_parsers import StrOutputParser
# from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
# from langchain_core.runnables import RunnableLambda
# from langchain_core.runnables.history import RunnableWithMessageHistory
# from langchain_groq import ChatGroq
# import os
# from dotenv import load_dotenv
# load_dotenv()

# if not os.getenv("GROQ_API_KEY"):
#     raise RuntimeError("GROQ_API_KEY set nahi hai. Pehle env variable set karein.")


# llm = ChatGroq(model="openai/gpt-oss-20b",  temperature=0)
# prompt = ChatPromptTemplate.from_messages([
#     ("system", "You are a concise backend engineering assistant."),
#     MessagesPlaceholder(variable_name="history"),
#     ("human", "{input}"),
# ])

# # Keep only the last 6 messages (approx. 3 turns) to control token usage
# trimmer = RunnableLambda(lambda x: {
#     **x,
#     "history": trim_messages(
#         x["history"],
#         max_tokens=6,
#         strategy="last",
#         token_counter=len,  # count messages for a quick demo; swap for a real token counter in prod
#         include_system=True,
#         allow_partial=False,
#     ),
# })

# base_chain = trimmer | prompt | llm | StrOutputParser()

# store: dict[str, InMemoryChatMessageHistory] = {}

# def get_session_history(session_id: str) -> InMemoryChatMessageHistory:
#     if session_id not in store:
#         store[session_id] = InMemoryChatMessageHistory()
#     return store[session_id]

# chat_chain = RunnableWithMessageHistory(
#     base_chain,
#     get_session_history,
#     input_messages_key="input",
#     history_messages_key="history",
# )

# config = {"configurable": {"session_id": "user-42-thread-1"}}

# print(chat_chain.invoke({"input": "Hi, I'm building a Node.js API with PostgreSQL."}, config=config))
# print(chat_chain.invoke({"input": "What database did I mention?"}, config=config))



# from langchain_core.messages import trim_messages
# from langchain_core.output_parsers import StrOutputParser
# from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
# from langchain_core.runnables import RunnableLambda
# from langchain_core.runnables.history import RunnableWithMessageHistory
# from langchain_groq import ChatGroq

from langchain_core.chat_history import InMemoryChatMessageHistory
from langchain_core.messages import trim_messages
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_core.runnables import RunnableLambda
from langchain_core.runnables.history import RunnableWithMessageHistory
from langchain_groq import ChatGroq  # library se import karo, groq_chat.py se nahi (warna woh poori file run ho jaati hai)
from dotenv import load_dotenv
import os
load_dotenv()

os.getenv("GROQ_API_KEY")

model = ChatGroq(model="openai/gpt-oss-20b", temperature=0)

prompt = ChatPromptTemplate.from_messages([
        ("system","you are the senior software engineer so give answer"),
        MessagesPlaceholder(variable_name="history"),  # history_messages_key se match hona chahiye
        ("human", "{input}")
])

# Keep only the last 6 messages (approx. 3 turns) to control token usage
trimmer = RunnableLambda(lambda x: {
    **x,
    "history": trim_messages(
        x["history"],
        max_tokens=6,
        strategy="last",
        token_counter=len,  # count messages for a quick demo; swap for a real token counter in prod
        include_system=True,
        allow_partial=False,
    ),
})
chain = trimmer|prompt|model|StrOutputParser()

store={}

def get_session_history(session_id: str) -> InMemoryChatMessageHistory:
    if session_id not in store:
        store[session_id] =InMemoryChatMessageHistory()

    return store[session_id]

chat_chain= RunnableWithMessageHistory(
    chain,
    get_session_history,
    input_messages_key="input",  # invoke({"input": ...}) wali key
    history_messages_key="history", 
)

config = {"configurable": {"session_id":"user123"}}

print(chat_chain.invoke({"input": "Hi, I'm building a Node.js API with PostgreSQL."}, config=config))
print(chat_chain.invoke({"input": "What database did I mention?"}, config=config))


