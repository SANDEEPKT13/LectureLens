
from langchain_core.documents import Document


def get_retriever(vector_store, k=4):
    """
    Create a similarity-based retriever.
    """

    return vector_store.as_retriever(
        search_type="similarity",
        search_kwargs={"k": k}
    )


def retrieve_documents(retriever, question: str):
    """
    Retrieve relevant documents for specific questions.
    """

    return retriever.invoke(question)


def retrieve_overview_documents(
    vector_store,
    video_id,
    max_chunks=20
):
    """
    Retrieve representative chunks from across a video.
    Useful for summaries and broad questions.
    """

    data = vector_store.get(
        where={"video_id": video_id},
        include=["documents", "metadatas"]
    )

    documents = data.get("documents", [])
    metadatas = data.get("metadatas", [])

    # Reconstruct LangChain Documents
    all_chunks = [
        Document(
            page_content=content,
            metadata=metadata
        )
        for content, metadata in zip(documents, metadatas)
    ]

    # Sort chunks chronologically
    all_chunks.sort(
        key=lambda doc: doc.metadata.get("start", 0)
    )

    total = len(all_chunks)

    if total <= max_chunks:
        return all_chunks

    # Select representative chunks across the timeline
    indices = [
        round(i * (total - 1) / (max_chunks - 1))
        for i in range(max_chunks)
    ]

    return [all_chunks[i] for i in indices]















# def get_retriever(vector_store, k=4):
#     """
#     Create a retriever from the Chroma vector store.
#     """

#     retriever = vector_store.as_retriever(
#         search_type="similarity",
#         search_kwargs={"k": k}
#     )

#     return retriever


# def retrieve_documents(retriever, question: str):
#     """
#     Retrieve relevant documents for a user question.
#     """

#     documents = retriever.invoke(question)

#     return documents










# I implemented a query-dependent retrieval strategy in my YouTube RAG application. For specific questions, 
# I use similarity-based retrieval from ChromaDB. For broad questions and video summaries, I retrieve 
# representative chunks distributed across the video timeline. This improves contextual coverage and helps 
# the LLM generate more comprehensive summaries."

# That's a genuinely useful engineering improvement, bro.

# Next, I'd recommend improving your answer-generation prompt 
# so the LLM can turn those 20 chunks into a coherent, well-structured video summary.

#  so i am doing a semantic retrevier and also a overview time based stamp retreiver 