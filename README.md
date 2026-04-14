# 🚀 RAG using MCP & LangGraph

<div align="center">
  
[![Python](https://img.shields.io/badge/Python-3.14-blue.svg)](https://www.python.org/)
[![OpenAI](https://img.shields.io/badge/OpenAI-GPT--4o-green.svg)](https://openai.com/)
[![LangGraph](https://img.shields.io/badge/LangGraph-Latest-purple.svg)](https://langchain-ai.github.io/langgraph/)
[![MCP](https://img.shields.io/badge/MCP-Model%20Context%20Protocol-orange.svg)](https://gofastmcp.com/)
[![License](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

A powerful **Retrieval-Augmented Generation (RAG)** system built with **LangGraph**, **Model Context Protocol (MCP)**, and **LangChain** that enables intelligent document retrieval and AI-powered responses.

</div>

---

## 📋 Table of Contents

- [Overview](#-overview)
- [Architecture](#-architecture)
- [Features](#-features)
- [Prerequisites](#-prerequisites)
- [Installation](#-installation)
- [Project Structure](#-project-structure)
- [Configuration](#-configuration)
- [Usage](#-usage)
- [How It Works](#-how-it-works)
- [Troubleshooting](#-troubleshooting)
- [Contributing](#-contributing)
- [License](#-license)

---

## 🎯 Overview

This project demonstrates a sophisticated **Retrieval-Augmented Generation (RAG)** system that combines:

- **LangGraph**: A framework for building stateful, multi-actor applications with language models
- **Model Context Protocol (MCP)**: A standardized protocol for exposing tools and data sources
- **LangChain**: Tools for working with language models and embeddings
- **FAISS**: Fast vector similarity search for document retrieval
- **OpenAI GPT-4o**: State-of-the-art language model for generating responses

### 🎓 What is RAG?

**RAG (Retrieval-Augmented Generation)** is a technique that:
1. **Retrieves** relevant documents from a knowledge base
2. **Augments** the LLM prompt with these documents
3. **Generates** accurate, context-aware responses

This approach ensures that the AI model has access to specific, relevant information when answering questions.

---

## 🏗️ Architecture

```
┌─────────────────────────────────────────────────────────────────┐
│                        USER QUERY                               │
└────────────────────────────┬────────────────────────────────────┘
                             │
                             ▼
        ┌────────────────────────────────────────┐
        │      LangGraph State Machine           │
        │  (client.py - Main Orchestrator)       │
        └────────────────────────────────────────┘
                   │                    │
        ┌──────────▼─────────┐  ┌──────▼──────────┐
        │   Chat Node        │  │   Tools Node    │
        │ (LLM decision)     │  │  (Tool exec)    │
        └──────────┬─────────┘  └──────┬──────────┘
                   │                    │
                   │ tools_condition    │
                   │ (router)           │
                   │                    │
        ┌──────────▼──────────────────────┐
        │  MCP Client Connection          │
        │  (Handles stdio communication)  │
        └──────────┬─────────────────────┘
                   │
        ┌──────────▼──────────────────────┐
        │    MCP Server (rag_server.py)   │
        │  - Loads PDF documents          │
        │  - Creates embeddings           │
        │  - Manages FAISS vectorstore    │
        └──────────┬─────────────────────┘
                   │
        ┌──────────▼──────────────────────┐
        │   RAG Function (MCP Tool)       │
        │  - Retrieves similar docs      │
        │  - Returns relevant content    │
        └──────────────────────────────────┘
```

---

## ✨ Features

- ✅ **Vector-based Document Retrieval**: Uses FAISS for fast similarity search
- ✅ **MCP Integration**: Exposes RAG tools via Model Context Protocol
- ✅ **Stateful Conversation**: LangGraph maintains conversation history
- ✅ **Intelligent Routing**: Automatically decides when to use tools
- ✅ **PDF Processing**: Automatically loads and chunks PDF documents
- ✅ **Async Support**: Non-blocking async/await operations
- ✅ **OpenAI GPT-4o**: Leverages cutting-edge language model
- ✅ **Easy to Extend**: Modular architecture for adding new tools

---

## 📦 Prerequisites

Before you begin, ensure you have the following installed:

- **Python 3.14+** (Download from [python.org](https://www.python.org/))
- **pip** (Python package manager - comes with Python)
- **OpenAI API Key** (Get from [platform.openai.com](https://platform.openai.com/api-keys))
- **A PDF file** named `IBM_Report.pdf` in the project directory

### System Requirements

| Component | Requirement |
|-----------|-------------|
| OS | Windows, macOS, or Linux |
| RAM | 4GB minimum (8GB recommended) |
| Python | 3.14 or higher |
| Internet | Required for OpenAI API calls |

---

## 🔧 Installation

### Step 1: Clone or Download the Project

```bash
cd "path/to/RAG using MCP langgraph"
```

### Step 2: Create a Virtual Environment

```bash
python -m venv venv
```

### Step 3: Activate the Virtual Environment

**On Windows:**
```bash
.\venv\Scripts\activate
```

**On macOS/Linux:**
```bash
source venv/bin/activate
```

### Step 4: Install Dependencies

```bash
pip install -r requirements.txt
```

The `requirements.txt` includes:
- `langchain` - LLM framework
- `langchain-openai` - OpenAI integration
- `langchain-text-splitters` - Document chunking
- `langchain-community` - Community tools (FAISS, PDF loader)
- `langchain-mcp-adapters` - MCP integration
- `langgraph` - Graph-based orchestration
- `fastmcp` - MCP server framework
- `faiss-cpu` - Vector similarity search
- `pypdf` - PDF processing
- `python-dotenv` - Environment variables

### Step 5: Setup Environment Variables

Create a `.env` file in the project root:

```env
OPENAI_API_KEY=sk-your-actual-api-key-here
```

**Finding your API Key:**
1. Go to [platform.openai.com/api-keys](https://platform.openai.com/api-keys)
2. Sign in or create an account
3. Click "Create new secret key"
4. Copy the key and paste it in your `.env` file

⚠️ **Security Note**: Never commit `.env` to version control!

### Step 6: Add Your PDF

Place your PDF file in the project folder:

```
RAG using MCP langgraph/
├── IBM_Report.pdf          ← Add your PDF here
├── client.py
├── rag_server.py
├── requirements.txt
├── .env
└── README.md
```

---

## 📂 Project Structure

```
RAG using MCP langgraph/
│
├── client.py                 # Main entry point - LangGraph orchestrator
│   ├── Initializes the state machine
│   ├── Manages chat and tool nodes
│   ├── Handles routing logic
│   └── Processes user queries
│
├── rag_server.py             # MCP Server - Document retrieval backend
│   ├── Loads PDF documents
│   ├── Creates vector embeddings
│   ├── Exposes rag_function as MCP tool
│   └── Manages FAISS vectorstore
│
├── requirements.txt          # Python dependencies
│   └── All necessary packages for the project
│
├── .env                      # Environment variables (create this)
│   └── OPENAI_API_KEY=sk-...
│
├── IBM_Report.pdf           # Your document (add this)
│   └── Source of knowledge for RAG
│
└── README.md                # This file!
```

### File Descriptions

| File | Purpose |
|------|---------|
| `client.py` | LangGraph orchestrator that manages the conversation flow and tool routing |
| `rag_server.py` | MCP server that handles document loading, vectorization, and retrieval |
| `requirements.txt` | Lists all Python package dependencies |
| `.env` | Stores sensitive credentials (OPENAI_API_KEY) |
| `IBM_Report.pdf` | Your knowledge base document (add your own) |

---

## ⚙️ Configuration

### Adjustable Parameters

#### In `rag_server.py`:

```python
# Chunk size for document splitting
chunk_size = 1000          # Size of each text chunk

# Overlap between chunks
chunk_overlap = 200        # Overlap to preserve context

# Embedding model
model = "text-embedding-3-small"  # Fast, efficient embeddings
```

#### In `client.py`:

```python
# LLM Model
model = ChatOpenAI(model = "gpt-4o-mini")  # Change to "gpt-4" for higher quality

# User query
content = "Give brief about the project."  # Modify your question here
```

### Environment Variables

| Variable | Description | Example |
|----------|-------------|---------|
| `OPENAI_API_KEY` | Your OpenAI API key | `sk-proj-xxx...` |

---

## 🚀 Usage

### Basic Usage

Run the project with:

```bash
python client.py
```

Or if using a virtual environment:

```bash
.\venv\Scripts\python.exe client.py
```

### Example Output

```
Starting MCP server 'rag' with transport 'stdio'

response: {
  'messages': [
    HumanMessage(content='Give brief about the project.'),
    AIMessage(content='The IBM project is a comprehensive initiative...')
  ]
}
```

### Modifying the Query

Edit `client.py` and change the user message:

```python
initial_state = {
    "messages": [
        HumanMessage(content="What are the key features discussed in this document?")
    ]
}
```

---

## 🧠 How It Works

### Step-by-Step Execution Flow

```
1. USER QUERY
   └─ "Give brief about the project."

2. LANGRAPH CHAT NODE
   └─ Sends query to LLM (GPT-4o)
      • LLM receives: Query + Available Tools Info
      • LLM decides: Should I use tools?

3. ROUTING DECISION (tools_condition)
   ├─ If "No tools needed" → Send response directly
   └─ If "Use tools" → Call rag_function

4. RAG FUNCTION EXECUTION
   ├─ Converts query to embeddings
   ├─ Searches FAISS vectorstore
   ├─ Retrieves top similar documents
   └─ Returns relevant content

5. LANGRAPH TOOL NODE
   └─ Executes the tool and captures results

6. SECOND LLM CALL
   └─ LLM reads:
      • Original query
      • Retrieved documents
      • Previous messages
      └─ Generates informed response

7. FINAL OUTPUT
   └─ Response with context from documents
```

### Example Scenario

```
Query: "What is the IBM project about?"

Vector Database contains:
- Doc 1: "IBM Project focuses on AI solutions..."
- Doc 2: "The initiative aims to improve..."
- Doc 3: "Key stakeholders include..."

Process:
1. Convert query to embeddings
2. Find 3-5 most similar documents
3. Combine: Query + Retrieved Docs
4. Send to GPT-4o
5. Get AI-powered response with sources

Result: "Based on the IBM Project documentation, 
it focuses on AI solutions with key stakeholders..."
```

---

## 🐛 Troubleshooting

### Common Issues and Solutions

#### 1. **ModuleNotFoundError: No module named 'pypdf'**

```bash
pip install pypdf
```

#### 2. **ModuleNotFoundError: No module named 'faiss'**

```bash
pip install faiss-cpu
```

#### 3. **OpenAI API Error: API key not found**

- Create `.env` file in project root
- Add: `OPENAI_API_KEY=sk-your-key-here`
- Ensure `.env` is in `.gitignore`

#### 4. **FileNotFoundError: IBM_Report.pdf not found**

- Add `IBM_Report.pdf` to the project directory
- Or change filename in `rag_server.py` line 15

#### 5. **Connection closed error**

- Ensure all packages are installed
- Check that OpenAI API key is valid
- Verify internet connection

#### 6. **ImportError: cannot import name 'add_messages'**

```bash
pip install --upgrade langchain langgraph
```

### Debug Mode

Add verbose logging to `client.py`:

```python
import logging
logging.basicConfig(level=logging.DEBUG)
```

---

## 🤝 Contributing

Contributions are welcome! Here's how you can help:

1. **Fork** the repository
2. **Create** a new branch (`git checkout -b feature/improvement`)
3. **Make** your changes
4. **Commit** with clear messages (`git commit -m "Add feature X"`)
5. **Push** to the branch (`git push origin feature/improvement`)
6. **Open** a Pull Request

### Areas to Contribute

- [ ] Add support for multiple file types (DOCX, TXT, etc.)
- [ ] Implement memory/conversation history
- [ ] Add web UI with Streamlit/FastAPI
- [ ] Support for multiple language models
- [ ] Improved document chunking strategies
- [ ] Add unit tests
- [ ] Performance optimization

---

## 📚 Learning Resources

- [LangGraph Documentation](https://langchain-ai.github.io/langgraph/)
- [LangChain Documentation](https://python.langchain.com/)
- [MCP Protocol](https://gofastmcp.com/)
- [OpenAI API Guide](https://platform.openai.com/docs/guides)
- [FAISS Documentation](https://github.com/facebookresearch/faiss)

---

## 📝 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

---

## 👨‍💻 Author

Created as part of the **Generative AI - KrishNaik Udemy Course**

### Credits

- **Framework**: LangChain + LangGraph
- **LLM**: OpenAI GPT-4o
- **Vector DB**: FAISS
- **MCP**: FastMCP

---

## 🌟 Show Your Support

If this project helped you, please consider:

- ⭐ Starring the repository
- 🐛 Reporting issues
- 💡 Suggesting improvements
- 📢 Sharing with others

---

## 📞 Support

For issues, questions, or suggestions:

1. **Check** the [Troubleshooting](#-troubleshooting) section
2. **Open** an issue on GitHub
3. **Review** existing discussions

---

<div align="center">
  
**Made with ❤️ for the AI Community**

Happy Learning! 🚀

</div>
