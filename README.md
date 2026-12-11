# 🎓 Lecture Lens — YouTube AI Research Assistant

**Ask questions. Explore ideas. Understand YouTube videos without watching them entirely.**

Lecture Lens is an AI-powered YouTube research assistant that allows users to interact with YouTube videos through natural language questions. Instead of manually searching through long videos, users can ask questions, get context-aware answers, explore important topics, and jump directly to relevant moments using timestamp-based citations.

The project uses a **Retrieval-Augmented Generation (RAG)** architecture built with Python, LangChain, Hugging Face embeddings, ChromaDB, and Groq.

---

## ✨ Features

- **YouTube Transcript Extraction:** Extracts video transcripts along with timestamps.
- **Intelligent Text Chunking:** Splits transcripts into smaller, manageable chunks for better retrieval.
- **Semantic Search:** Retrieves relevant transcript chunks based on the user's question.
- **AI-Powered Answers:** Uses an LLM to generate answers grounded in the retrieved transcript.
- **Timestamp-Based Citations:** Provides references to relevant video moments so users can jump to the original content.
- **Conversation Memory:** Maintains chat history during a running session.
- **Follow-up Question Understanding:** Rewrites context-dependent questions using previous conversation history.
- **Persistent Vector Storage:** Stores embeddings and transcript data in ChromaDB for reuse across program executions.
- **Dual Retrieval Strategy:**
  - Similarity-based retrieval for specific questions.
  - Timeline-based overview retrieval for broad questions and video summaries.

---

## 🛠️ Tech Stack

| Technology | Purpose |
|---|---|
| Python | Core application and RAG pipeline |
| LangChain | RAG orchestration and document processing |
| Hugging Face | Text embeddings |
| ChromaDB | Vector database and persistent storage |
| Groq | LLM inference and answer generation |
| YouTube Data API | YouTube video metadata |
| YouTube Transcript API | Transcript extraction |
| Python-dotenv | Environment variable management |

---

## 🧠 How It Works

Lecture Lens follows a Retrieval-Augmented Generation (RAG) pipeline.

### 1. Video Ingestion
The user provides a YouTube URL. The system extracts the video ID, retrieves video metadata, and fetches its transcript with timestamps.

### 2. Document Processing
The transcript is converted into LangChain documents containing useful metadata such as video ID, title, channel, timestamp, and video URL.

### 3. Text Chunking
The transcript is divided into smaller chunks to make information retrieval more effective.

### 4. Embedding Generation
Hugging Face embedding models convert the text chunks into numerical vector representations.

### 5. Vector Storage
The generated embeddings, transcript chunks, and metadata are stored in a persistent ChromaDB vector database.

### 6. Intelligent Retrieval
When a user asks a question, the system selects an appropriate retrieval strategy:

- **Similarity Retrieval:** Finds the most relevant chunks for specific questions.
- **Overview Retrieval:** Selects representative chunks across the video timeline for broad questions and summaries.

### 7. Answer Generation
The retrieved context and user question are passed to the Groq-powered LLM, which generates a context-aware response with timestamp references.

### 8. Conversation Memory
Previous messages are used to understand follow-up questions and maintain conversational context during the current program session.

---

## 📂 Project Structure

```text
ytqna/
│
├── youtube_rag/
│   │
│   ├── ingestion/
│   │   ├── __init__.py
│   │   ├── youtube_client.py
│   │   └── transcript_loader.py
│   │
│   ├── processing/
│   │   ├── __init__.py
│   │   ├── document_builder.py
│   │   └── text_splitter.py
│   │
│   ├── embeddings/
│   │   ├── __init__.py
│   │   └── embedder.py
│   │
│   ├── vectorstore/
│   │   ├── __init__.py
│   │   └── chroma_store.py
│   │
│   ├── rag/
│   │   ├── __init__.py
│   │   ├── retriever.py
│   │   └── chain.py
│   │
│   ├── config.py
│   └── main.py
│
├── data/
│   └── chroma_db/
│
├── .env
├── .gitignore
└── requirements.txt
```

---

## ⚙️ Getting Started

### Prerequisites

- Python 3.10+
- YouTube Data API key
- Groq API key

### 1. Clone the Repository

```bash
git clone https://github.com/YOUR_USERNAME/ytqna.git
cd ytqna
```

### 2. Create a Virtual Environment

```bash
python -m venv venv
```

Activate it:

**Windows**
```bash
venv\Scripts\activate
```

** macOS / Linux**
```bash
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure Environment Variables

Create a `.env` file in the project root:

```env
YOUTUBE_API_KEY=your_youtube_api_key
GROQ_API_KEY=your_groq_api_key
```

Add your actual API keys. Never commit your `.env` file to GitHub.

### 5. Run the Application

From the project root:

```bash
python -m youtube_rag.main
```

Follow the terminal instructions, enter a YouTube URL, and start asking questions about the video.

---

## 💡 Example Usage

**Input:**

```text
Enter YouTube URL:
https://youtu.be/mIq16gw7kQ4
```

Example questions:

```text
What is this video about?

Who is Jeff Yan?

What did he build?

When did he launch it?
```

The system retrieves relevant transcript information and generates answers using the LLM. Answers include timestamp references when supported by the retrieved context.

---

## 🔍 Retrieval Strategies

One of the key improvements in Lecture Lens is its dual retrieval approach.

| Strategy | When it is used | How it works |
|---|---|---|
| Similarity Retrieval | Specific questions | Retrieves the top relevant transcript chunks using vector similarity |
| Overview Retrieval | Broad questions and summaries | Selects representative chunks distributed across the video timeline |

This helps the system handle both focused questions and questions that require understanding the overall video.

---

## 🚀 Current Development Status

**Implemented**
- YouTube metadata and transcript extraction
- Transcript processing and chunking
- Hugging Face embeddings
- Persistent ChromaDB vector storage
- Similarity-based retrieval
- Timeline-based overview retrieval
- Groq-powered answer generation
- Timestamp-based citations
- Conversation memory and follow-up question rewriting

**Planned**
- Improve answer quality and structured video summaries
- Persistent conversation history across application restarts
- Node.js and Express.js REST API
- React.js frontend and interactive chat interface
- Application deployment

---

## 🎯 Project Goal

The long-term goal of Lecture Lens is to build an interactive AI research platform that makes video-based learning and information discovery faster, easier, and more accessible.

Rather than simply summarizing videos, Lecture Lens aims to let users **have meaningful conversations with video content**.

---

**Built with Python, LangChain, Hugging Face, ChromaDB, and Groq.**
