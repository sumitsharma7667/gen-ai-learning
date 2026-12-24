import os
from dotenv import load_dotenv
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate
from langchain_groq import ChatGroq

# .env file se GROQ_API_KEY ko environment mein load karo
load_dotenv()

if not os.getenv("GROQ_API_KEY"):
    raise RuntimeError("GROQ_API_KEY set nahi hai. Pehle env variable set karein.")

# 1. Model (fast hosted inference)
llm = ChatGroq(
    model="openai/gpt-oss-20b",  # llama-3.3-70b-versatile ab Groq par available nahi hai
    temperature=0,
)

# 2. Direct call (sanity check)
direct = llm.invoke("Ek line mein batao ki inference kya hai.")
print("Direct:", direct.content)

# 3. LCEL chain (prompt | llm | parser)
prompt = ChatPromptTemplate.from_messages([
    ("system", "Tum ek practical developer assistant ho. Short aur clear jawab do."),
    ("user", "{topic} ke baare mein 2 bullet points likho."),
])

chain = prompt | llm | StrOutputParser()

result = chain.invoke({"topic": "LCEL pipe operator"})
print("\nLCEL Chain:\n" + result)
