# 📚 Architecture & Design Documentation

## Table of Contents
1. [System Architecture](#system-architecture)
2. [Component Details](#component-details)
3. [Data Flow](#data-flow)
4. [Design Decisions](#design-decisions)
5. [Extension Points](#extension-points)

---

## System Architecture

### High-Level Overview

```
┌─────────────────────────────────────────────────────────┐
│           USER APPLICATION LAYER                        │
│         (client.py - LangGraph Orchestrator)            │
└─────────────────────┬───────────────────────────────────┘
                      │ Request/Response
                      ▼
┌─────────────────────────────────────────────────────────┐
│        MODEL CONTEXT PROTOCOL (MCP)                     │
│      Communication Layer (stdio-based)                  │
└─────────────────────┬───────────────────────────────────┘
                      │ Tool Execution
                      ▼
┌─────────────────────────────────────────────────────────┐
│        BACKEND SERVICE LAYER                            │
│      (rag_server.py - MCP Server)                      │
│  - DocumentLoader  │  - VectorStore  │  - ToolDefinition
└─────────────────────────────────────────────────────────┘
                      │ Data Access
                      ▼
┌─────────────────────────────────────────────────────────┐
│        EXTERNAL SERVICES                                │
│  - OpenAI API     │  - FAISS Index   │  - PDF Files    │
└─────────────────────────────────────────────────────────┘
```

---

## Component Details

### 1. **client.py** - Orchestration Layer

**Responsibility**: Manage conversation flow and routing

```python
class RAGState(TypedDict):
    """Represents the state of the conversation."""
    messages: Annotated[list[BaseMessage], add_messages]
```

**Key Nodes**:

#### Chat Node
```python
def chat_node(state: RAGState):
    """Process user message with LLM."""
    messages = state["messages"]
    response = llm_with_tools.invoke(messages)
    return {"messages": [response]}
```
- Receives user query
- Calls LLM with available tools
- LLM decides if tools are needed
- Returns response or tool request

#### Tools Router
```python
graph.add_conditional_edges("chat", tools_condition)
```
- Reads LLM output
- Routes to tools node if tools called
- Routes to END if response generated
- Handled by `tools_condition` from langgraph.prebuilt

#### Tools Execution Node
```python
tools = ToolNode(tools_list)
graph.add_node("tools", tools)
```
- Executes MCP tools
- Captures results
- Returns results back to chat node

**State Machine Flow**:
```
START → chat_node → tools_condition
                         ├─ "tools" → execute tools → chat_node
                         └─ "end" → END
```

---

### 2. **rag_server.py** - Backend Service

**Responsibility**: Document management and retrieval

#### Initialization Phase
```python
# Load documents
document = PyPDFLoader("IBM_Report.pdf").load()

# Split into chunks
chunks = RecursiveCharacterTextSplitter(
    chunk_size=1000,
    chunk_overlap=200
).split_documents(document)

# Create embeddings
embeddings_model = OpenAIEmbeddings(model="text-embedding-3-small")

# Build vector store
retriever = FAISS.from_documents(chunks, embeddings_model).as_retriever()
```

#### MCP Tool Definition
```python
@mcp.tool()
async def rag_function(query: str) -> str:
    """Retrieve relevant documents from vectorDB."""
    response = await retriever.ainvoke(query)
    return "\n\n".join([doc.page_content for doc in response])
```

**Features**:
- Async retrieval for performance
- DocString for LLM understanding
- Type hints for clarity
- Formatted output for readability

---

## Data Flow

### Query Resolution Pipeline

```
Step 1: User Input
├─ Input: "What is the IBM project?"
└─ Format: HumanMessage object

Step 2: LangGraph Chat Node
├─ State: Store message in messages list
├─ Action: Invoke LLM with tools
└─ Output: AIMessage with tool_calls or content

Step 3: Conditional Routing
├─ Condition: Check for tool_calls in AIMessage
├─ If empty (no tools needed): Go to END
└─ If present (tools needed): Go to Tools Node

Step 4: MCP Tool Execution
├─ Connect: MCP Client connects to MCP Server
├─ Send: Tool name + parameters via stdio
├─ Execute: Server runs rag_function
└─ Return: DocContent as string

Step 5: Vector Similarity Search (in rag_function)
├─ Embed: Convert query to 384-dim vector
├─ Search: Find top-K similar chunks
├─ Score: Cosine similarity ranking
└─ Format: Return as formatted string

Step 6: Loop Back to Chat Node
├─ State: Append tool output to messages
├─ Action: Invoke LLM again with context
└─ Output: Final AIMessage with response

Step 7: Response Format
├─ Return: messages list with all history
├─ Content: Final response with context
└─ Format: Accessible via response["messages"][-1].content
```

### Token Flow in Embed Operation

```
PDF Text (50,000 tokens)
    ↓
Chunking (1000 tokens per chunk, 200 overlap)
    ↓
50 chunks of ~1KB each
    ↓
Batch Embedding
    ↓
50 vectors (384 dimensions each)
    ↓
FAISS Index
    ↓
Query (50 tokens)
    ↓
Query Embed (384 dims)
    ↓
Similarity Search → Top 3 chunks (3000 tokens)
    ↓
LLM Prompt = Query + Top 3 chunks + Context
    ↓
GPT-4o Generation
    ↓
Response
```

---

## Design Decisions

### 1. **Why MCP?**

✅ **Benefits**:
- Standardized tool protocol
- Decouples client from server
- Each component is independent
- Easy to add new tools
- Process isolation

⚠️ **Trade-offs**:
- Extra IPC overhead
- Debugging complexity
- But isolation worth it for reliability

**Alternative**: Direct library import (less extensible)

### 2. **Why LangGraph?**

✅ **Benefits**:
- Native state management
- Conditional routing out of box
- Tool integration built-in
- Clean flow definition
- Persistent state

⚠️ **Trade-offs**:
- Learning curve
- Extra abstraction layer
- But enables complex workflows

**Alternative**: Manual flow control (harder to maintain)

### 3. **Why FAISS?**

✅ **Benefits**:
- Fast similarity search
- CPU efficient
- Scalable
- Battle-tested (by Meta)
- Simple API

⚠️ **Trade-offs**:
- In-memory only
- Not persistent
- Limited filtering

**Alternative**: 
- Pinecone (cloud, costs $)
- Weaviate (heavy, local)
- Milvus (complex setup)

### 4. **Why Recursive Chunking?**

✅ **Benefits**:
- Preserves semantic structure
- Splits hierarchically
- No hard chunk boundaries
- Overlap for context

⚠️ **Trade-offs**:
- Slower than simple split
- But quality worth it

```python
# Tries each separator until text fits
RecursiveCharacterTextSplitter(
    separators=["\n\n", "\n", " ", ""]  # Hierarchical
)
```

### 5. **Why Text-Embedding-3-Small?**

✅ **Benefits**:
- Fast to embed (parallel processing)
- Cheap (OpenAI pricing)
- Good quality still
- 384 dimensions (vs 1536 for large)

⚠️ **Trade-offs**:
- Slightly less accurate than Large
- But 20x cheaper, that's worth it for most use cases

**Alternative**: text-embedding-3-large (better, 6x cost)

---

## Extension Points

### 1. **Add New Tool**

```python
# In rag_server.py
@mcp.tool()
async def summarize_documents(query: str) -> str:
    """Summarize documents matching query."""
    docs = await retriever.ainvoke(query)
    summary = await llm.apredict(
        "Summarize: {text}",
        text="\n\n".join([d.page_content for d in docs])
    )
    return summary

# In client.py - automatically available!
# LLM can now decide to use summarize_documents too
```

### 2. **Change LLM Model**

```python
# In client.py
model = ChatOpenAI(
    model="gpt-4",  # Change this
    temperature=0.7
)
```

### 3. **Add Memory/History**

```python
# Use buffer memory from LangChain
from langchain.memory import ConversationBufferMemory

memory = ConversationBufferMemory(return_messages=True)

# In chat_node
def chat_node(state: RAGState):
    messages = state["messages"]
    historical = memory.load_memory_variables({})
    all_messages = historical + messages
    response = llm_with_tools.invoke(all_messages)
    memory.save_context({"input": messages[-1]}, {"output": response})
    return {"messages": [response]}
```

### 4. **Support Multiple File Types**

```python
from langchain_community.document_loaders import (
    TextLoader,
    DocxLoader,
    UnstructuredMarkdownLoader
)

# Load based on file extension
loaders = {
    '.pdf': PyPDFLoader,
    '.txt': TextLoader,
    '.docx': DocxLoader,
    '.md': UnstructuredMarkdownLoader,
}

docs = []
for ext, loader_class in loaders.items():
    files = glob(f"documents/*{ext}")
    for f in files:
        loader = loader_class(f)
        docs.extend(loader.load())

chunks = text_splitter.split_documents(docs)
```

### 5. **Add Web UI**

```python
# Use Streamlit
import streamlit as st

st.title("RAG System")
query = st.text_input("Ask a question:")

if query:
    response = asyncio.run(main(query))
    st.write(response["messages"][-1].content)
```

---

## Performance Optimization

### Chunking Strategy
- **Current**: 1000 tokens, 200 overlap
- **Fast**: 500 tokens, 0 overlap (more chunks)
- **Quality**: 2000 tokens, 400 overlap (fewer chunks)

### Embedding Model
- **Current**: text-embedding-3-small (fast, cheap)
- **Better**: text-embedding-3-large (slower, costlier)

### Vector Search
- **Current**: Default K=4
- **Adjust**: Change in retriever.search(k=10)

### LLM Temperature
- **Current**: 0.7 (default)
- **Deterministic**: 0 (always same)
- **Creative**: 1+ (more variation)

---

## Troubleshooting Architecture

| Issue | Root Cause | Solution |
|-------|-----------|----------|
| Slow retrieval | Too many chunks | Reduce K or use smaller chunks |
| Poor responses | Bad chunk quality | Adjust chunk size |
| High costs | Too many API calls | Use cheaper model or cache |
| Irrelevant docs | Bad embeddings | Switch to large model |
| Memory issues | Large vectorstore | Use FAISS indexing or split files |

---

## Future Improvements

- [ ] Implement caching for embeddings
- [ ] Support for real-time document updates
- [ ] Multi-query expansion
- [ ] Reranking for better relevance
- [ ] Persistent vectorstore (not memory-only)
- [ ] Streaming responses
- [ ] Web UI with FastAPI
- [ ] Docker support
- [ ] Unit tests
- [ ] Performance benchmarks

---

**Last Updated**: April 14, 2026
**Version**: 1.0.0
