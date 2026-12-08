# Udemy Agentic AI

A collection of standalone Python exercises for learning the building blocks of LLM and agent applications. The examples use Google's Gemini models through both the Google GenAI SDK and OpenAI-compatible APIs, plus LangChain, LangGraph, vector stores, queues, and external services.

This repository is a set of focused experiments, not one integrated application. Each numbered directory can be explored independently; some examples make live API calls or require a local database or microphone.

## Learning modules

| Directory | What it demonstrates |
| --- | --- |
| [`01_Tokenization/`](./01_Tokenization/) | Tokenize text and decode tokens with `tiktoken` using a GPT-4o encoding. |
| [`02_hello_world/`](./02_hello_world/) | Send a basic prompt to Gemini using the Google GenAI SDK and the OpenAI-compatible client. |
| [`03_Prompts/`](./03_Prompts/) | Compare zero-shot and few-shot prompting, and a multi-step prompt that asks for `START`, `PLAN`, and `OUTPUT` JSON responses. |
| [`04_RAG/`](./04_RAG/) | Load the bundled `nodejs.pdf`, split it into chunks, embed and index it in Qdrant, then retrieve relevant passages to answer a question with page references. |
| [`05_RAG_Queue/`](./05_RAG_Queue/) | Submit RAG questions through a FastAPI endpoint, enqueue work with RQ and Valkey, and retrieve results by job ID. The worker queries the `learning_rag` Qdrant collection. |
| [`06_image_modal/`](./06_image_modal/) | Send text and an image URL to Gemini and request an image caption. |
| [`07_langgraph_learn/`](./07_langgraph_learn/) | Build LangGraph state graphs, pass messages through nodes, and persist graph checkpoints with MongoDB. |
| [`08_mem_agent/`](./08_mem_agent/) | Use Mem0 to search and store conversation memories, with Gemini for generation and embeddings, Qdrant for vector storage, and Neo4j for graph storage. |
| [`09_voice_agent/`](./09_voice_agent/) | Capture microphone audio, transcribe it with SpeechRecognition, send the transcript to Gemini, and speak the response with `pyttsx3`. |

## Setup

Use Python and install the pinned dependencies:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

Create a local `.env` from [`.env.example`](./.env.example) only if you do not already have one:

```powershell
if (-not (Test-Path .env)) { Copy-Item .env.example .env }
```

Set the values required by the modules you plan to run:

- `GEMINI_API_KEY` is used by the Gemini examples.
- `MONGO_INITDB_ROOT_PASSWORD` configures the MongoDB container; `MONGODB_URI` is used by the LangGraph MongoDB checkpointer.
- `NEO4J_URL`, `NEO4J_USERNAME`, and `NEO4J_PASSWORD` configure the Neo4j graph store in the Mem0 example.

Keep one local `.env` file at the repository root. The examples that use `python-dotenv` search upward from their script directory and load this root file. Do not create per-module `.env` files, commit `.env`, or put real credentials in `.env.example`.

## Running examples

From the repository root, these commands run standalone demos:

```powershell
python 01_Tokenization/main.py
python 02_hello_world/main.py
python 03_Prompts/zero-shot.py
```

The RAG indexing and retrieval scripts use a local Qdrant instance. Start it, index the bundled PDF, then run a retrieval query:

```powershell
docker compose -f 04_RAG/docker-compose.yml up -d
python 04_RAG/index.py
python 04_RAG/chat_retrieval.py
```

The queued RAG example also needs Valkey from `05_RAG_Queue/docker-compose.yml`, a running RQ worker, and the `learning_rag` collection in Qdrant. The queue Compose file starts Valkey; it does not start Qdrant.

The MongoDB checkpointer example uses the MongoDB service in `07_langgraph_learn/docker-compose.yml`. The Mem0 example uses the Qdrant service in `08_mem_agent/docker-compose.yml` and a configured Neo4j instance.

## External services and hardware

- Gemini examples require a valid API key and network access.
- RAG examples require Qdrant; the queued RAG example additionally requires Valkey and an RQ worker.
- The LangGraph checkpointer requires MongoDB.
- The Mem0 example requires Qdrant and Neo4j.
- The voice agent requires microphone access and audio playback support.
