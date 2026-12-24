from typing import List
from langchain_chroma import Chroma
from langchain_core.documents import Document
from langchain_core.embeddings import Embeddings
from langchain_core.language_models.fake_chat_models import FakeListChatModel
from langchain_core.prompts import ChatPromptTemplate
from langchain_text_splitters import RecursiveCharacterTextSplitter
# LangChain 1.x moved these chains from `langchain.chains` to the `langchain_classic` package
from langchain_classic.chains import create_retrieval_chain
from langchain_classic.chains.combine_documents import create_stuff_documents_chain


class TinyKeywordEmbeddings(Embeddings):
    VOCAB = ["langchain", "rag", "vector", "retriever", "chain", "chroma", "api"]

    def _embed(self, text: str) -> List[float]:
        t = text.lower()
        return [float(t.count(word)) for word in self.VOCAB]

    def embed_documents(self, texts: List[str]) -> List[List[float]]:
        return [self._embed(t) for t in texts]

    def embed_query(self, text: str) -> List[float]:
        return self._embed(text)


PERSIST_DIR = "./chroma_rag_db"
COLLECTION = "rag_demo"

raw_docs = [
    Document(
        page_content=(
            "Chroma stores embeddings and metadata on disk so retrieval chains "
            "do not have to re-embed documents on every restart."
        ),
        metadata={"source": "docs/chroma"},
    ),
    Document(
        page_content=(
            "create_stuff_documents_chain injects retrieved chunks into the "
            "ChatPromptTemplate context slot before calling the LLM."
        ),
        metadata={"source": "docs/chains"},
    ),
]

splitter = RecursiveCharacterTextSplitter(chunk_size=180, chunk_overlap=30)
splits = splitter.split_documents(raw_docs)

# Har chunk ki fixed id: dobara run karne par same id update hoti hai, duplicate nahi banta
ids = [f"{d.metadata['source']}-{i}" for i, d in enumerate(splits)]

# 1. Disk-backed Vector Store (pehle run mein create, baad mein reuse)
vectorstore = Chroma.from_documents(
    documents=splits,
    embedding=TinyKeywordEmbeddings(),
    ids=ids,
    collection_name=COLLECTION,
    persist_directory=PERSIST_DIR,
)

# Agar baad ke runs mein re-ingest nahi karna:
# vectorstore = Chroma(
#     collection_name=COLLECTION,
#     embedding_function=TinyKeywordEmbeddings(),
#     persist_directory=PERSIST_DIR,
# )

retriever = vectorstore.as_retriever(search_kwargs={"k": 2})

# 2. Chat Prompt + Document Chain + Retrieval Chain
prompt = ChatPromptTemplate.from_messages([
    (
        "system",
        "Answer only using the provided context. If unsure, say you don't know.\n\nContext:\n{context}",
    ),
    ("human", "{input}"),
])

llm = FakeListChatModel(
    responses=[
        "Chroma disk par vectors save rakhta hai aur retrieval chain wahi se chunks nikaal kar stuff chain ke zariye answer banati hai."
    ]
)

document_chain = create_stuff_documents_chain(llm=llm, prompt=prompt)
retrieval_chain = create_retrieval_chain(retriever, document_chain)

result = retrieval_chain.invoke({"input": "Why persist Chroma on disk?"})
print("Answer:", result["answer"])
print("Sources:", [d.metadata for d in result["context"]])