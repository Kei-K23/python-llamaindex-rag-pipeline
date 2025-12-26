import chromadb

db = chromadb.PersistentClient(path="./chroma_db")

# create collection
chroma_collection = db.get_or_create_collection(
    "python_llamaindex_rag_pipeline")
