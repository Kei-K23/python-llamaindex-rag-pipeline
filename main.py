import asyncio
from src.moderation_checker.moderate import moderate, sanitize
from src.rag_pipeline.rag import get_or_create_index, query_engine_builder


async def main():
    index = get_or_create_index("data")
    query_engine = query_engine_builder(index)

    # user_query = "Client Meetings အတွက် ၀တ်စားဆင်ယင်ပုံ နမူနာများကား အဘယ်နည်း။"
    user_query = "What is the fucking dress code examples for Client Meetings?"

    result = moderate(user_query)

    if result["action"] == "block":
        print("Blocked: Inappropriate content detected. Please ask a respectful, work-appropriate question.")
        return
    elif result["action"] == "mask":
        print(
            f"Masked: Inappropriate content detected in your question. Please ask a respectful, work-appropriate question. Masked your question: '{sanitize(user_query)}'")
        return
    else:
        response = query_engine.query(user_query)
        print(response)


if __name__ == "__main__":
    asyncio.run(main())
