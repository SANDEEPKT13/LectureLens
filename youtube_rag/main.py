
# # from youtube_rag.config import (
# #     YOUTUBE_API_KEY,
# #     GROQ_API_KEY,
# #     EMBEDDING_MODEL,
# #     CHUNK_SIZE,
# #     CHUNK_OVERLAP
# # )

# # print("Configuration loaded successfully!")

# # print("YouTube API configured:", bool(YOUTUBE_API_KEY))
# # print("Groq API configured:", bool(GROQ_API_KEY))

# # print("Embedding Model:", EMBEDDING_MODEL)
# # print("Chunk Size:", CHUNK_SIZE)
# # print("Chunk Overlap:", CHUNK_OVERLAP)



# # from youtube_rag.ingestion.youtube_client import (
# #     extract_video_id,
# #     get_video_details
# # )

# # url = input("Enter YouTube video URL: ")

# # try:
# #     video_id = extract_video_id(url)

# #     print("\nVideo ID:", video_id)

# #     details = get_video_details(video_id)

# #     print("\n========== VIDEO DETAILS ==========")

# #     for key, value in details.items():
# #         print(f"{key}: {value}")

# # except Exception as error:
# #     print("\nError:", error)




# from youtube_rag.ingestion.youtube_client import extract_video_id
# from youtube_rag.ingestion.transcript_loader import get_transcript


# url = input("Enter YouTube URL: ")

# try:
#     # Extract video ID
#     video_id = extract_video_id(url)

#     print("\nVideo ID:", video_id)

#     # Fetch transcript
#     transcript = get_transcript(video_id)

#     print("\nTranscript fetched successfully!")

#     print("\nTotal segments:", len(transcript))

#     # Display first 5 segments
#     print("\n========== TRANSCRIPT ==========")

#     for segment in transcript[:5]:

#         print(
#             f"[{segment['start']:.2f}s] "
#             f"{segment['text']}"
#         )

# except Exception as error:

#     print("\nError:", error)




# ==========================================
# 1. IMPORTS
# ==========================================

from youtube_rag.ingestion.youtube_client import (
    extract_video_id,
    get_video_details
)

from youtube_rag.ingestion.transcript_loader import get_transcript

from youtube_rag.processing.document_builder import build_document
from youtube_rag.processing.text_splitter import split_document

from youtube_rag.embeddings.embedder import get_embedding_model

from youtube_rag.vectorstore.chroma_store import create_vector_store

from youtube_rag.rag.retriever import (
    get_retriever,
    retrieve_documents,
    retrieve_overview_documents
)

from youtube_rag.rag.chain import (
    create_rag_chain,
    create_question_rewriter,
    rewrite_question,
    generate_answer
)


def format_timestamp(seconds):
    """
    Convert seconds into MM:SS format.
    """

    minutes = int(seconds // 60)
    remaining_seconds = int(seconds % 60)

    return f"{minutes:02d}:{remaining_seconds:02d}"



# helper ftn 
def is_overview_question(question):

    question = question.lower()

    overview_phrases = [
        "what is this video about",
        "what's this video about",
        "summarize this video",
        "summarise this video",
        "give me a summary",
        "overview of this video",
        "explain this video",
        "main topic of this video"
    ]

    return any(
        phrase in question
        for phrase in overview_phrases
    )


# ==========================================
# 2. MAIN FUNCTION
# ==========================================

def main():

    print("\n===== YOUTUBE AI RESEARCH ASSISTANT =====")

    try:

        # ----------------------------------
        # STEP 1: GET YOUTUBE VIDEO
        # ----------------------------------

        url = input("\nEnter YouTube URL: ")

        video_id = extract_video_id(url)

        print("\nVideo ID:", video_id)


        # ----------------------------------
        # STEP 2: FETCH VIDEO DETAILS
        # ----------------------------------

        video_details = get_video_details(video_id)

        print("\nVideo Title:", video_details["title"])
        print("Channel:", video_details["channel"])


        # ----------------------------------
        # STEP 3: FETCH TRANSCRIPT
        # ----------------------------------

        transcript = get_transcript(video_id)

        print("\nTranscript fetched successfully!")
        print("Total transcript segments:", len(transcript))


        # ----------------------------------
        # STEP 4: BUILD DOCUMENT
        # ----------------------------------

        document = build_document(
            transcript,
            video_details
        )

        print("\nDocument created successfully!")


        # ----------------------------------
                # STEP 5: SPLIT INTO CHUNKS
        # ----------------------------------

        chunks = split_document(document)
        print("\n========== TIMESTAMP TEST ==========")

        for i, chunk in enumerate(chunks[:5]):
            print(f"\nChunk {i + 1}")
            print("Text:", chunk.page_content)
            print("Start:", chunk.metadata["start"])
            print("Duration:", chunk.metadata["duration"])

        print("\nTotal chunks created:", len(chunks))



        # ----------------------------------
        # STEP 6: GENERATE EMBEDDINGS
        # ----------------------------------

        embedding_model = get_embedding_model()

        print("\nEmbedding model initialized!")


        # ----------------------------------
        # STEP 7: STORE IN CHROMADB
        # ----------------------------------

        vector_store = create_vector_store(
            chunks,
            embedding_model
        )

        print("\nVector database created!")
        print(
            "Stored chunks:",
            vector_store._collection.count()
        )


        # ----------------------------------
        # STEP 8: CREATE RETRIEVER
        # ----------------------------------

        retriever = get_retriever(
            vector_store,
            k=4
        )

        print("\nRetriever initialized!")


        # ----------------------------------
        # STEP 9: CREATE RAG CHAIN
        # ----------------------------------

        rag_chain = create_rag_chain()

        print("\nLLM chain initialized!")


        
        # ----------------------------------
        # STEP 10: QUESTION-ANSWER LOOP
        # ----------------------------------

        chat_history = []

        question_rewriter = create_question_rewriter()

        while True:

            question = input(
                "\nAsk a question about the video "
                "(type 'exit' to quit): "
            )

            if question.lower().strip() == "exit":
                print("\nExiting YouTube AI Research Assistant.")
                break

            if not question.strip():
                print("Please enter a valid question.")
                continue

            try:
                # Rewrite follow-up question
                standalone_question = rewrite_question(
                    question,
                    chat_history,
                    question_rewriter
                )
                print("\nOriginal Question:", question)
                print("Rewritten Question:", standalone_question)

                # Retrieve relevant chunks
                if is_overview_question(question):
                
                    print("\nUsing video overview retrieval...")

                    results = retrieve_overview_documents(
                        vector_store,
                        video_id,
                        max_chunks=20
                    )

                else:
                
                    print("\nUsing semantic similarity retrieval...")

                    results = retrieve_documents(
                        retriever,
                        standalone_question
                    )

                print("\n========== RETRIEVED CHUNKS ==========")

                for i, doc in enumerate(results):
                    print(f"\nChunk {i + 1}:")
                    print("Content:", doc.page_content)
                    print("Metadata:", doc.metadata)

                print("\n======================================")

                # Generate answer
                answer = generate_answer(
                    results,
                    standalone_question,
                    rag_chain,
                    chat_history
                )

                print("\n========== AI ANSWER ==========")
                print(answer)

                # Display citations
                print("\n========== VIDEO SOURCES ==========")

                seen_timestamps = set()
                source_number = 1

                for doc in results:

                    start_time = doc.metadata.get("start")

                    if start_time is None or start_time in seen_timestamps:
                        continue

                    seen_timestamps.add(start_time)

                    timestamp = format_timestamp(start_time)
                    source_video_id = doc.metadata.get("video_id")

                    if not source_video_id:
                        continue

                    youtube_url = (
                        f"https://www.youtube.com/watch?v={source_video_id}"
                        f"&t={int(start_time)}s"
                    )

                    print(f"\nSource {source_number}")
                    print("Timestamp:", timestamp)
                    print("Content:", doc.page_content[:200])
                    print("Watch:", youtube_url)

                    source_number += 1

                # Save successful conversation
                chat_history.append({
                    "question": question,
                    "answer": answer
                })

            except Exception as error:
                print("\nError while processing your question:", error)
                print("Please try again.")
                continue

    except Exception as error:
        print("\nApplication startup error:", error)


# ==========================================
# 3. APPLICATION ENTRY POINT
# ==========================================

if __name__ == "__main__":
    main()















# main()
# │
# ├── try:
# │   ├── Fetch YouTube video
# │   ├── Fetch transcript
# │   ├── Build documents
# │   ├── Create embeddings
# │   ├── Store in ChromaDB
# │   ├── Initialize retriever
# │   ├── Initialize RAG chain
# │   │
# │   ├── chat_history = []
# │   ├── question_rewriter = ...
# │   │
# │   └── while True:
# │       ├── Get question
# │       ├── try:
# │       │   ├── Rewrite question
# │       │   ├── Retrieve chunks
# │       │   ├── Generate answer
# │       │   ├── Display citations
# │       │   └── Save conversation
# │       │
# │       └── except:
# │           └── Display error and continue
# │
# └── except:
#     └── Display startup error
