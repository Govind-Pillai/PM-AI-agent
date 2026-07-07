import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), ".."))

from watchdog.observers import Observer
from watchdog.events import FileSystemEventHandler
from langchain_openai import OpenAIEmbeddings
from langchain_chroma import Chroma
from langchain_text_splitters import CharacterTextSplitter
from dotenv import load_dotenv
import os

load_dotenv()

class RawDocsWatcher(FileSystemEventHandler):
    def __init__(self):
        self.embeddings = OpenAIEmbeddings(
            base_url=os.getenv("LM_STUDIO_BASE_URL"),
            api_key=os.getenv("LM_STUDIO_API_KEY")
        )
        self.vector_store = Chroma(
            persist_directory=os.getenv("VECTOR_DB_PATH"),
            embedding_function=self.embeddings
        )
        self.text_splitter = CharacterTextSplitter(chunk_size=500, chunk_overlap=50)
    
    def on_modified(self, event):
        if not event.is_directory:
            self.index_file(event.src_path)
    
    def on_created(self, event):
        if not event.is_directory:
            self.index_file(event.src_path)
    
    def index_file(self, file_path):
        with open(file_path, 'r', encoding='utf-8') as f:
            content = f.read()
        texts = self.text_splitter.split_text(content)
        self.vector_store.add_texts(texts, metadatas=[{"source": file_path}]*len(texts))
        print(f"Indexed: {file_path}")

def start_file_watcher():
    event_handler = RawDocsWatcher()
    observer = Observer()
    observer.schedule(event_handler, path="./resources/raw_docs", recursive=True)
    observer.start()
    print("File watcher running. Monitoring resources/raw_docs...")
    try:
        while True:
            pass
    except KeyboardInterrupt:
        observer.stop()
    observer.join()
