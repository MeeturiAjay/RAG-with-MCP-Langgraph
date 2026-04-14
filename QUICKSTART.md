# ⚡ Quick Start Guide

Get the RAG project running in **5 minutes**!

---

## 🎯 5-Minute Setup

### 1️⃣ Install Python (if not already installed)

Download from: https://www.python.org/downloads/

✅ Make sure to check "Add Python to PATH" during installation

---

### 2️⃣ Open Terminal & Navigate to Project

```bash
cd "C:\Users\meetu\Generative AI - KrishNaik Udemy\RAG using MCP langgraph"
```

---

### 3️⃣ Create & Activate Virtual Environment

```bash
# Create virtual environment
python -m venv venv

# Activate it (Windows)
.\venv\Scripts\activate

# Activate it (Mac/Linux)
source venv/bin/activate
```

✅ You should see `(venv)` at the start of your terminal line

---

### 4️⃣ Install All Dependencies

```bash
pip install -r requirements.txt
```

⏱️ This takes ~2-3 minutes

---

### 5️⃣ Setup Your OpenAI API Key

**Get your API Key:**
1. Go to: https://platform.openai.com/api-keys
2. Login or Sign Up
3. Click "Create new secret key"
4. Copy the key

**Create `.env` file in project folder:**

Create new file named `.env` with content:
```
OPENAI_API_KEY=sk-your-key-here
```

Example:
```
OPENAI_API_KEY=sk-proj-aBcDeFgHiJkLmNoPqRsTuVwXyZ
```

---

### 6️⃣ Run the Project!

```bash
python client.py
```

### ✨ Expected Output:

```
Starting MCP server 'rag' with transport 'stdio'

response: {'messages': [HumanMessage(content='Give brief about the project.'), 
AIMessage(content='Could you please provide more context...')]}
```

🎉 **You're done!** The RAG system is working!

---

## 🔄 Next Steps

### ✏️ Try Different Queries

Edit `client.py` around line 52:

```python
initial_state = {"messages": [HumanMessage(content="YOUR_QUESTION_HERE")]}
```

### Examples:

```python
# Question 1
"What are the main topics covered in this document?"

# Question 2
"Give me a summary of the key findings"

# Question 3
"What are the challenges mentioned?"

# Question 4
"List all the recommendations provided"
```

Then run: `python client.py`

---

## ❌ Troubleshooting

### Problem: "No module named 'pypdf'"
```bash
pip install pypdf
```

### Problem: "API key not found"
- Check `.env` file exists
- Check it has `OPENAI_API_KEY=sk-your-key`
- Make sure no extra spaces

### Problem: "IBM_Report.pdf not found"
- Add `IBM_Report.pdf` to the project folder
- Or change filename in `rag_server.py` line 15

### Problem: "Connection closed"
- Restart terminal
- Reinstall: `pip install -r requirements.txt`

---

## 📚 Learn More

See [README.md](README.md) for:
- Detailed architecture explanation
- How the system works step-by-step
- Configuration options
- Advanced usage

---

## 🎓 Key Concepts

| Concept | Meaning |
|---------|---------|
| **RAG** | Get relevant docs, then ask AI about them |
| **Embeddings** | Convert text to numbers for comparison |
| **FAISS** | Fast way to find similar documents |
| **MCP** | Protocol for AI tools to talk to each other |
| **LangGraph** | Framework for AI workflows |

---

## 💡 What's Happening?

```
1. You ask a question
   ↓
2. System converts your question to embeddings (numbers)
   ↓
3. Searches PDF documents for similar content
   ↓
4. Sends question + matching docs to AI
   ↓
5. AI reads docs and answers your question
   ↓
6. You get an informed, accurate answer
```

---

## 🚀 Ready to Explore?

Modify, experiment, and build! Here are some ideas:

- [x] Run with different PDF files
- [x] Ask different types of questions
- [x] Adjust chunk size in `rag_server.py`
- [x] Try different embedding models
- [x] Read the full [README.md](README.md)

**Happy Learning!** 🎉

---

*For detailed explanations, see the main [README.md](README.md)*
