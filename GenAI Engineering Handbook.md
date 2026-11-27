# GenAI Engineering Handbook

## How to Use This Handbook
This is not a list of projects. Each project is intended to teach one major GenAI concept.

For every project:
1. Understand the business problem.
2. Build the minimum version.
3. Add stretch goals.
4. Write lessons learned.
5. Push to GitHub.

---

# Project 1: Local AI Assistant

## Why This Exists
Every GenAI application starts by talking to a model. Before learning LangChain, RAG or agents, learn how an LLM actually receives messages and returns responses.

## What You Will Build
A local ChatGPT clone using Ollama and GPT-OSS.

## User Story
A user opens a terminal and chats with their personal local assistant.

## Architecture
```mermaid
flowchart LR
User-->CLI
CLI-->OpenAIClient
OpenAIClient-->Ollama
Ollama-->GPTOSS
GPTOSS-->Ollama
Ollama-->CLI
CLI-->User
```

## Deliverables
- Chat loop
- Streaming responses
- Configurable system prompt

## What You Learn
- Messages
- Tokens
- Temperature
- Context window

## Success Criteria
- Maintains conversation.
- Supports streaming.

---

# Project 2: Persistent Chat Memory

## Business Problem
Users expect ChatGPT-like apps to remember previous discussions.

## Build
Store chat history inside SQLite.

## Architecture
```mermaid
flowchart TB
User-->UI
UI-->SQLite
UI-->LLM
SQLite-->HistoryManager
HistoryManager-->PromptBuilder
PromptBuilder-->LLM
LLM-->User
```

## Tables
messages
conversations
users

## Stretch Goal
Conversation summaries.

## What You Learn
- Persistence
- Session handling
- Basic memory

---

# Project 3: Resume Intelligence Engine

## Real Use Case
HR teams manually screen thousands of resumes.

## Build
Extract structured information from resumes.

## Architecture
```mermaid
flowchart LR
ResumePDF-->Parser
Parser-->Text
Text-->LLM
LLM-->SchemaValidator
SchemaValidator-->JSON
```

## Output
- Skills
- Experience
- Education
- Projects

## Learn
- Structured output
- Pydantic
- Validation

---

# Project 4: Semantic Search Engine

## Problem
Keyword search misses meaning.

## Example
Searching 'deep learning' should return documents mentioning neural networks.

## Architecture
```mermaid
flowchart TB
Doc-->Embedder
Embedder-->VectorDB
Query-->EmbedQuery
EmbedQuery-->VectorDB
VectorDB-->SimilaritySearch
SimilaritySearch-->Results
```

## Learn
- Embeddings
- Similarity search
- Vector databases

---

# Project 5: PDF Chatbot (RAG)

## Why RAG Exists
LLMs cannot know your private documents.

## Architecture
```mermaid
flowchart TB
PDF-->Chunking
Chunking-->Embedding
Embedding-->ChromaDB

UserQuestion-->QueryEmbedding
QueryEmbedding-->Retriever
Retriever-->ChromaDB

ChromaDB-->RelevantChunks
RelevantChunks-->PromptBuilder
PromptBuilder-->GPTOSS
GPTOSS-->Answer
```

## Build Steps
1. Upload PDF.
2. Extract text.
3. Split chunks.
4. Generate embeddings.
5. Store embeddings.
6. Retrieve context.
7. Ask LLM.
8. Return answer.

## Common Mistakes
- Huge chunks
- No overlap
- Missing citations

---

# Project 6: Long-Term Memory System

## Goal
Assistant remembers important facts.

## Architecture
```mermaid
flowchart LR
Conversation-->MemoryExtractor
MemoryExtractor-->MemoryStore
MemoryStore-->Retriever
Retriever-->PromptBuilder
PromptBuilder-->LLM
```

## Example Stored Memory
- User likes Python
- User uses Ollama
- User is learning GenAI

## Learn
- Episodic memory
- Semantic memory

---

# Project 7: Tool Calling Assistant

## Problem
LLMs cannot calculate accurately or access files alone.

## Architecture
```mermaid
flowchart TD
User-->Agent
Agent-->ToolSelector
ToolSelector-->Calculator
ToolSelector-->FileTool
ToolSelector-->SearchTool
Calculator-->Agent
FileTool-->Agent
SearchTool-->Agent
Agent-->Response
```

## Learn
- Function calling
- Tool routing
- Structured tool outputs

---

# Project 8: LangChain RAG

## Goal
Learn orchestration patterns.

## Components
- Retriever
- PromptTemplate
- ChatOllama
- Chain

## Learn
Why frameworks exist and what they simplify.

---

# Project 9: LangGraph Research Agent

## Problem
Complex work requires multiple steps.

## Architecture
```mermaid
flowchart TD
Question-->Planner
Planner-->Researcher
Researcher-->Summarizer
Summarizer-->Reviewer
Reviewer-->Answer
```

## Learn
- State
- Nodes
- Edges
- Conditional routing

---

# Project 10: Enterprise Knowledge Assistant

## Final Capstone
Combines every previous project.

## Architecture
```mermaid
flowchart TB
User-->Frontend
Frontend-->FastAPI
FastAPI-->Auth
FastAPI-->Memory
FastAPI-->Retriever
Retriever-->VectorDB
FastAPI-->Agent
Agent-->Tools
Agent-->GPTOSS
Memory-->SQLite
VectorDB-->Chroma
GPTOSS-->Response
Response-->Frontend
```

## Features
- User authentication
- Chat memory
- PDF upload
- RAG search
- Citations
- Tool calling
- Agent workflows

## Portfolio Value
Excellent

## Interview Topics Covered
- RAG
- Memory
- Embeddings
- Agents
- Tool Calling
- LangChain
- LangGraph
- APIs
- Databases

---

# Recommended Learning Order
1. Local Assistant
2. SQLite Memory
3. Structured Output
4. Semantic Search
5. PDF RAG
6. Long-Term Memory
7. Tool Calling
8. LangChain
9. LangGraph
10. Enterprise Assistant

This sequence teaches the majority of practical GenAI engineering concepts used in modern applications.
