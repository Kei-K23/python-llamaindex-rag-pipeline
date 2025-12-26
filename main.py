import asyncio
from src.rag import index_documents, load_documents, query_engine_builder


async def main():
    documents = load_documents("data")
    index = index_documents(documents)
    query_engine = query_engine_builder(index)

    response = query_engine.query(
        "What is the dress code examples for Client Meetings?")
    print(response)


if __name__ == "__main__":
    asyncio.run(main())
