from langchain_openai import ChatOpenAI, OpenAIEmbeddings
from langchain_community.vectorstores import Chroma
from dotenv import load_dotenv
import os

load_dotenv()

llm = ChatOpenAI(
    base_url=os.getenv("LM_STUDIO_BASE_URL"),
    api_key=os.getenv("LM_STUDIO_API_KEY"),
    model=os.getenv("MODEL_NAME")
)

embeddings = OpenAIEmbeddings(
    base_url=os.getenv("LM_STUDIO_BASE_URL"),
    api_key=os.getenv("LM_STUDIO_API_KEY")
)

def get_vector_store():
    path = os.getenv("VECTOR_DB_PATH")
    os.makedirs(path, exist_ok=True)
    return Chroma(
        persist_directory=path,
        embedding_function=embeddings
    )

def retrieve_context(query: str, k: int = 3):
    try:
        db = get_vector_store()
        return db.similarity_search(query, k=k)
    except:
        return []
