
from langchain_core.prompts import ChatPromptTemplate


def get_rag_prompt():
    prompt = ChatPromptTemplate.from_template(
        """
        You are a helpful AI YouTube research assistant.

        Answer the user's question using ONLY the
        context provided below.

        If the answer is not available in the context,
        clearly say that the video does not provide
        enough information.

        Do not make up information.

        Conversation History:
        {chat_history}

        Context:
        {context}

        Question:
        {question}

        Answer:
        """
    )

    return prompt


def get_question_rewriter_prompt():
    prompt = ChatPromptTemplate.from_template(
        """
        Given the conversation history and the latest
        user question, rewrite the latest question into
        a standalone question.

        Resolve references such as "he", "she", "they",
        "it", and "that" using the conversation history.

        Do not answer the question.
        If the question is already standalone, return it
        unchanged.

        Conversation History:
        {chat_history}

        Latest Question:
        {question}

        Standalone Question:
        """
    )

    return prompt
