from langchain_qdrant import QdrantVectorStore
from langchain_openai import OpenAIEmbeddings
from langchain_core.documents import Document as LangchainDocument
from langchain_text_splitters import RecursiveCharacterTextSplitter
from typing import List
from qdrant_client import models, QdrantClient
from qdrant_client.http.models import Distance, VectorParams
from core.config import Config

class SingletonMeta(type):
    _instances = {}

    def __call__(cls, *args, **kwargs):
        if cls not in cls._instances:
            instance = super().__call__(*args, **kwargs)
            cls._instances[cls] = instance
        return cls._instances[cls]

class KnowledgeStore(metaclass=SingletonMeta):
    def __init__(self, collection_name: str = "default"):
        client = QdrantClient(
            host=Config().qdrant_config.qdrant_host,
            port=Config().qdrant_config.qdrant_port,
            prefer_grpc=True,
        )
        if not client.collection_exists(collection_name):
            client.create_collection(
                collection_name=collection_name,
                vectors_config=VectorParams(size=1536, distance=Distance.COSINE),
            )
        self.embeddings = OpenAIEmbeddings(
            openai_api_key=Config().openai_config.openai_api_key,
            model="text-embedding-3-small"
        )
        self.qdrant = QdrantVectorStore(
            client=client,
            embedding=self.embeddings,
            collection_name=collection_name, 
        )

    def add_text(self, knowledge_id: int, text: str): 
        text_splitter = RecursiveCharacterTextSplitter(
            chunk_size=1000,
            chunk_overlap=200,
        )
        document = LangchainDocument(
            page_content=text, 
            metadata={"knowledge_id": knowledge_id}
        )
        splitted_docs = text_splitter.split_documents([document])
        self.qdrant.add_documents(splitted_docs)

    def query(self, knowledge_id: int, text: str, n_results: int = 3) -> List[str]:
        docs = self.qdrant.similarity_search(
            query=text,
            k=n_results,
            filter=models.Filter(
                must=[
                    models.FieldCondition(
                        key="metadata.knowledge_id",
                        match=models.MatchValue(
                            value=knowledge_id
                        ),
                    ),
                ]
            )
        )
        return [doc.page_content for doc in docs]

