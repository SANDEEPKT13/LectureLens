
from langchain_core.documents import Document


def build_document(transcript: list, video_details: dict) -> list:
    """
    Convert transcript segments into LangChain Documents.
    Preserve timestamps in metadata.
    """

    documents = []

    for segment in transcript:

        metadata = {
            "video_id": video_details["video_id"],
            "title": video_details["title"],
            "channel": video_details["channel"],
            "url": f"https://www.youtube.com/watch?v={video_details['video_id']}",
            "start": segment["start"],
            "duration": segment["duration"]
        }

        document = Document(
            page_content=segment["text"],
            metadata=metadata
        )

        documents.append(document)

    return documents
