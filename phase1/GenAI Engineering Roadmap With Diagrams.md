# GenAI Engineering Roadmap (90-Day Project-Based Learning Path)

## Goal
Become a practical GenAI Engineer by building progressively complex projects.

---

# Project 1: Local Chat Assistant

## Use Case
Build a private ChatGPT-like assistant running entirely on your machine using Ollama and GPT-OSS.

## Concepts
- Ollama
- GPT-OSS
- OpenAI-compatible APIs
- Conversation handling

## System Design
```mermaid
flowchart LR
User --> App
App --> Ollama
Ollama --> GPTOSS[GPT-OSS 20B]
GPTOSS --> Ollama
Ollama --> App
App --> User
```

## Steps
1. Install Ollama.
2. Pull GPT-OSS.
3. Connect through OpenAI client.
4. Build CLI chat.
5. Add streaming responses.

---

# Project 2: Multi-Session Chatbot

## Use Case
Store and resume conversations.

## System Design
```mermaid
flowchart LR
User --> ChatUI
ChatUI --> SQLite
ChatUI --> LLM
LLM --> ChatUI
```

## Steps
1. Create SQLite database.
2. Store sessions and messages.
3. Load previous chats.
4. Add session management.

---

# Project 3: Prompt Evaluation Studio

## Use Case
Compare prompts and identify best-performing prompt templates.

## System Design
```mermaid
flowchart TD
PromptA --> LLM
PromptB --> LLM
PromptC --> LLM
LLM --> Evaluator
Evaluator --> Results
```

## Steps
1. Define prompt templates.
2. Run same input.
3. Capture outputs.
4. Score responses.
5. Compare results.

---

# Project 4: Resume Parser

## Use Case
Extract structured candidate information from resumes.

## System Design
```mermaid
flowchart LR
ResumePDF --> Extractor
Extractor --> LLM
LLM --> JSON
```

## Steps
1. Parse PDF.
2. Extract text.
3. Create schema.
4. Generate structured output.
5. Validate using Pydantic.

---

# Project 5: Invoice Extraction

## Use Case
Automate finance document processing.

## System Design
```mermaid
flowchart LR
Invoice --> OCR
OCR --> LLM
LLM --> StructuredData
```

## Steps
1. Load invoice.
2. Extract text.
3. Design output schema.
4. Generate JSON.
5. Validate fields.

---

# Project 6: Semantic Search Engine

## Use Case
Search documents by meaning instead of keywords.

## System Design
```mermaid
flowchart TD
Documents --> Embeddings
Embeddings --> VectorDB
Query --> EmbedQuery
EmbedQuery --> VectorDB
VectorDB --> Results
```

## Steps
1. Create embeddings.
2. Store vectors.
3. Embed query.
4. Similarity search.
5. Return top results.

---

# Project 7: PDF Chatbot (RAG)

## Use Case
Talk to PDFs like ChatGPT.

## System Design
```mermaid
flowchart TD
PDF --> Chunker
Chunker --> Embeddings
Embeddings --> ChromaDB
Question --> Retriever
Retriever --> Context
Context --> GPTOSS
GPTOSS --> Answer
```

## Steps
1. Parse PDF.
2. Chunk documents.
3. Generate embeddings.
4. Store in Chroma.
5. Retrieve context.
6. Generate answer.

---

# Project 8: Multi-Document Research Assistant

## Use Case
Analyze multiple PDFs and answer with citations.

## System Design
```mermaid
flowchart LR
PDFs --> VectorDB
Question --> Retriever
Retriever --> Sources
Sources --> LLM
LLM --> Answer
```

## Steps
1. Load multiple docs.
2. Index in Chroma.
3. Add metadata.
4. Retrieve relevant chunks.
5. Add citations.

---

# Project 9: AI Memory Layer

## Use Case
Personalized assistant remembering user facts.

## System Design
```mermaid
flowchart TD
Conversation --> MemoryExtractor
MemoryExtractor --> ChromaDB
Question --> Retriever
Retriever --> Memories
Memories --> LLM
```

## Steps
1. Detect memory-worthy facts.
2. Generate embeddings.
3. Store memories.
4. Retrieve relevant memories.
5. Inject into prompts.

---

# Project 10: Tool Calling Agent

## Use Case
LLM decides when to use external tools.

## System Design
```mermaid
flowchart TD
User --> LLM
LLM --> Calculator
LLM --> Search
LLM --> Files
Calculator --> LLM
Search --> LLM
Files --> LLM
LLM --> Response
```

## Steps
1. Create tools.
2. Define schemas.
3. Register tools.
4. Route requests.
5. Execute tool calls.

---

# Project 11: LangChain RAG Assistant

## Use Case
Production-style orchestration.

## System Design
```mermaid
flowchart LR
Retriever --> Prompt
Prompt --> ChatOllama
ChatOllama --> Response
```

## Steps
1. Learn LCEL.
2. Build retriever chain.
3. Add prompt templates.
4. Create RAG pipeline.

---

# Project 12: LangGraph Research Agent

## Use Case
Multi-step reasoning workflow.

## System Design
```mermaid
flowchart TD
Question --> Planner
Planner --> Researcher
Researcher --> Summarizer
Summarizer --> Reviewer
Reviewer --> Answer
```

## Steps
1. Create state.
2. Define nodes.
3. Connect edges.
4. Add routing.
5. Execute workflow.

---

# Project 13: Coding Agent

## Use Case
Generate, review and improve code.

## System Design
```mermaid
flowchart TD
UserTask --> Planner
Planner --> Coder
Coder --> Reviewer
Reviewer --> Fixer
Fixer --> FinalCode
```

## Steps
1. Create coding node.
2. Review node.
3. Feedback loop.
4. Produce final output.

---

# Project 14: Agentic RAG

## Use Case
Agent decides whether retrieval is needed.

## System Design
```mermaid
flowchart TD
Question --> Router
Router --> Retrieve
Router --> DirectAnswer
Retrieve --> LLM
DirectAnswer --> LLM
LLM --> Response
```

## Steps
1. Create router.
2. Decide retrieval path.
3. Execute retrieval.
4. Generate answer.

---

# Project 15: RAG Evaluation Platform

## Use Case
Measure answer quality.

## System Design
```mermaid
flowchart LR
Dataset --> RAG
RAG --> Evaluation
Evaluation --> Metrics
```

## Steps
1. Create test set.
2. Run evaluation.
3. Measure faithfulness.
4. Measure relevance.
5. Track improvements.

---

# Project 16: LoRA Fine-Tuning

## Use Case
Customize models efficiently.

## System Design
```mermaid
flowchart LR
Dataset --> Trainer
Trainer --> LoRAAdapter
LoRAAdapter --> Model
```

## Steps
1. Prepare dataset.
2. Configure LoRA.
3. Train adapter.
4. Evaluate results.

---

# Project 17: Multi-Agent Software Company

## Use Case
Software generation using specialized agents.

## System Design
```mermaid
flowchart TD
Request --> ProductManager
ProductManager --> Architect
Architect --> Developer
Developer --> Tester
Tester --> Reviewer
Reviewer --> FinalOutput
```

## Steps
1. Create agent roles.
2. Define state passing.
3. Implement communication.
4. Generate artifacts.

---

# Project 18: Production GenAI Platform

## Use Case
Real enterprise-ready AI application.

## System Design
```mermaid
flowchart TD
Client --> FastAPI
FastAPI --> Redis
FastAPI --> PostgreSQL
FastAPI --> Ollama
PostgreSQL --> pgvector
Ollama --> GPTOSS
```

## Steps
1. Build API layer.
2. Add authentication.
3. Add caching.
4. Add vector search.
5. Deploy.

---

# Final Capstone

Combine:
- GPT-OSS
- Ollama
- SQLite
- ChromaDB
- LangChain
- LangGraph
- Tool Calling
- Memory
- Evaluation
- FastAPI

Build a complete enterprise knowledge assistant.
