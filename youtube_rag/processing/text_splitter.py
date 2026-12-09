

from langchain_text_splitters import RecursiveCharacterTextSplitter

from youtube_rag.config import CHUNK_SIZE, CHUNK_OVERLAP


def split_document(documents):

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=CHUNK_SIZE,
        chunk_overlap=CHUNK_OVERLAP,
        separators=["\n\n", "\n", " ", ""]
    )

    chunks = splitter.split_documents(documents)

    return chunks
