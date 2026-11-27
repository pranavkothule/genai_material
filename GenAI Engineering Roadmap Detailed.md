# 90-Day GenAI Engineering Roadmap

## Goal
Become a practical GenAI Engineer capable of building production-style AI applications using Ollama, GPT-OSS, RAG, Memory, LangChain, LangGraph, Evaluation, and Agent Systems.

---

# Phase 1: Local LLM Foundations (Week 1)

## Project 1: Local Chat Assistant

### Real Use Case
A private ChatGPT-like assistant that runs completely on your machine.

### Concepts
- Ollama
- GPT-OSS
- OpenAI-compatible APIs
- Prompting
- Conversation flow

### Steps
1. Install Ollama.
2. Download GPT-OSS model.
3. Connect via OpenAI client.
4. Send a single prompt.
5. Add chat loop.
6. Add system prompt.
7. Save chat logs.

### Deliverables
- CLI chatbot
- Streaming responses

### Portfolio Value
⭐⭐⭐

---

## Project 2: Multi-Session Chatbot

### Real Use Case
Customer support conversations that can be resumed later.

### Concepts
- SQLite
- Persistence
- Session management

### Steps
1. Create SQLite database.
2. Store conversation IDs.
3. Save messages.
4. Load previous sessions.
5. Display chat history.

### Deliverables
- Session browser
- Stored conversations

### Portfolio Value
⭐⭐⭐

---

# Phase 2: Prompt Engineering (Week 2)

## Project 3: Prompt Playground

### Real Use Case
Testing prompts before deploying AI systems.

### Concepts
- Temperature
- System prompts
- Few-shot prompting

### Steps
1. Create UI.
2. Add prompt input.
3. Add parameter controls.
4. Compare outputs.
5. Save experiments.

### Deliverables
- Prompt lab
- Prompt comparison tool

### Portfolio Value
⭐⭐⭐⭐

---

# Phase 3: Structured Outputs (Week 3)

## Project 4: Resume Parser

### Real Use Case
HR systems extracting candidate data automatically.

### Concepts
- Pydantic
- JSON output
- Validation

### Steps
1. Upload PDF.
2. Extract text.
3. Define schema.
4. Generate structured output.
5. Validate JSON.
6. Export results.

### Deliverables
- Resume parser API

### Portfolio Value
⭐⭐⭐⭐

---

## Project 5: Invoice Intelligence System

### Real Use Case
Finance departments processing invoices automatically.

### Steps
1. Upload invoice.
2. Extract text.
3. Define invoice schema.
4. Extract values.
5. Validate totals.
6. Export JSON.

### Concepts
- Extraction
- Validation
- Automation

### Portfolio Value
⭐⭐⭐⭐

---

# Phase 4: Embeddings (Week 4)

## Project 6: Semantic Search Engine

### Real Use Case
Search documents by meaning instead of keywords.

### Concepts
- Embeddings
- Cosine similarity
- Vector search

### Steps
1. Create dataset.
2. Generate embeddings.
3. Store vectors.
4. Implement similarity search.
5. Rank results.

### Deliverables
- Semantic search tool

### Portfolio Value
⭐⭐⭐⭐⭐

---

## Project 7: Personal Knowledge Base

### Real Use Case
Search personal notes and study materials.

### Steps
1. Import notes.
2. Chunk content.
3. Generate embeddings.
4. Store in ChromaDB.
5. Ask questions.

### Portfolio Value
⭐⭐⭐⭐⭐

---

# Phase 5: RAG Systems (Weeks 5-6)

## Project 8: PDF Chatbot

### Real Use Case
Document assistant for companies.

### Concepts
- RAG
- Chunking
- Retrieval
- ChromaDB

### Steps
1. Load PDF.
2. Split into chunks.
3. Generate embeddings.
4. Store in ChromaDB.
5. Retrieve top chunks.
6. Build prompt.
7. Generate answer.

### Deliverables
- PDF Q&A assistant

### Portfolio Value
⭐⭐⭐⭐⭐

---

## Project 9: Multi-Document Research Assistant

### Real Use Case
Research across books, PDFs and company knowledge.

### Steps
1. Index multiple PDFs.
2. Store metadata.
3. Add filtering.
4. Implement citations.
5. Generate answers.

### Portfolio Value
⭐⭐⭐⭐⭐

---

# Phase 6: AI Memory Systems (Week 7)

## Project 10: Chat Memory Layer

### Real Use Case
Personal assistants remembering users.

### Concepts
- Short-term memory
- SQLite

### Steps
1. Store conversations.
2. Retrieve recent messages.
3. Manage context window.
4. Summarize old chats.

### Portfolio Value
⭐⭐⭐⭐

---

## Project 11: Long-Term Memory System

### Real Use Case
AI remembers preferences over weeks/months.

### Concepts
- Semantic memory
- Retrieval memory

### Steps
1. Extract user facts.
2. Create embeddings.
3. Store memory.
4. Retrieve relevant facts.
5. Inject into prompts.

### Portfolio Value
⭐⭐⭐⭐⭐

---

# Phase 7: Tool Calling (Week 8)

## Project 12: Multi-Tool Agent

### Real Use Case
AI assistant performing actions.

### Tools
- Calculator
- File search
- Notes

### Steps
1. Define tools.
2. Define schemas.
3. Register tools.
4. Let model choose tools.
5. Return results.

### Portfolio Value
⭐⭐⭐⭐⭐

---

# Phase 8: LangChain (Week 9)

## Project 13: Knowledge Assistant

### Real Use Case
Enterprise internal assistant.

### Concepts
- PromptTemplate
- Chains
- Retrievers
- LCEL

### Steps
1. Build retriever.
2. Build prompt chain.
3. Add memory.
4. Add sources.

### Portfolio Value
⭐⭐⭐⭐⭐

---

# Phase 9: LangGraph (Week 10)

## Project 14: Research Agent

### Real Use Case
Analyst assistant.

### Workflow
Question -> Planner -> Researcher -> Summarizer -> Reviewer

### Steps
1. Create graph state.
2. Create nodes.
3. Define edges.
4. Add routing.
5. Execute graph.

### Portfolio Value
⭐⭐⭐⭐⭐

---

## Project 15: Coding Agent

### Real Use Case
AI software engineer assistant.

### Workflow
Task -> Planner -> Coder -> Reviewer -> Fixer

### Concepts
- Multi-step execution
- Agent workflows

### Portfolio Value
⭐⭐⭐⭐⭐

---

# Phase 10: Agentic RAG (Week 11)

## Project 16: Intelligent Knowledge Agent

### Real Use Case
Decides when to search, retrieve, remember or use tools.

### Steps
1. Add memory.
2. Add retrieval.
3. Add tools.
4. Add routing.
5. Add evaluation.

### Portfolio Value
⭐⭐⭐⭐⭐

---

# Phase 11: Evaluation (Week 12)

## Project 17: RAG Evaluation Platform

### Real Use Case
Measure answer quality.

### Concepts
- RAGAS
- DeepEval
- Faithfulness
- Relevance

### Steps
1. Create test dataset.
2. Generate answers.
3. Evaluate quality.
4. Compare versions.

### Portfolio Value
⭐⭐⭐⭐⭐

---

# Phase 12: Production Engineering

## Project 18: FastAPI GenAI Backend

### Real Use Case
Production API service.

### Concepts
- FastAPI
- Async APIs
- Background jobs

### Steps
1. Create API endpoints.
2. Connect model.
3. Add logging.
4. Add caching.
5. Add monitoring.

### Portfolio Value
⭐⭐⭐⭐⭐

---

## Final Capstone 1: Enterprise RAG Platform

Features:
- Multi-user
- Memory
- Citations
- Document search
- Authentication

Concepts Covered:
- RAG
- Memory
- APIs
- Evaluation

---

## Final Capstone 2: AI Coding Assistant

Features:
- Repo search
- Code explanation
- Test generation
- Review suggestions

Concepts Covered:
- Agents
- Tool calling
- Retrieval

---

## Final Capstone 3: Multi-Agent Research Company

Agents:
- Planner
- Researcher
- Writer
- Critic

Concepts Covered:
- LangGraph
- Multi-Agent Systems
- Evaluation
- Memory

---

# Recommended Stack

Learning Phase
- Ollama
- GPT-OSS
- SQLite
- ChromaDB

Advanced Phase
- LangChain
- LangGraph
- FastAPI

Production Phase
- PostgreSQL
- pgvector
- Redis
- Docker

This roadmap covers most modern GenAI engineering concepts while producing portfolio-worthy projects.
