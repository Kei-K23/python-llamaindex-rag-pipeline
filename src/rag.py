from llama_index.core.query_engine import RetrieverQueryEngine
from llama_index.core.retrievers import VectorIndexRetriever
from llama_index.core.node_parser import SentenceSplitter
from llama_index.core import Settings, SimpleDirectoryReader, StorageContext, VectorStoreIndex, get_response_synthesizer
from llama_index.embeddings.huggingface import HuggingFaceEmbedding
from llama_index.vector_stores.chroma import ChromaVectorStore
from src.chromadb import chroma_collection
from src.ollama import ollama


embed_model = HuggingFaceEmbedding(model_name="BAAI/bge-small-en-v1.5")
Settings.embed_model = embed_model

splitter = SentenceSplitter(
    chunk_size=500,
    chunk_overlap=50,
)

vector_store = ChromaVectorStore(chroma_collection=chroma_collection)
storage_context = StorageContext.from_defaults(vector_store=vector_store)


def load_documents(directory: str):
    """Load documents from a directory."""
    reader = SimpleDirectoryReader(directory)
    documents = reader.load_data()
    return documents


def index_documents(documents):
    """Index documents."""
    nodes = splitter.get_nodes_from_documents(documents)
    index = VectorStoreIndex(
        nodes, storage_context=storage_context, show_progress=True)
    return index


def query_engine_builder(index, top_k: int = 7) -> RetrieverQueryEngine:
    """Create a query engine."""
    # retriever = DocumentSummaryIndexEmbeddingRetriever(
    #     index=index, similarity_top_k=top_k, embed_model=embed_model)
    retriever = VectorIndexRetriever(
        index=index,
        similarity_top_k=top_k,
        embed_model=embed_model,
    )

    response_synthesizer = get_response_synthesizer(
        llm=ollama
    )

    query_engine = RetrieverQueryEngine(
        retriever=retriever,
        response_synthesizer=response_synthesizer,
    )

    return query_engine
