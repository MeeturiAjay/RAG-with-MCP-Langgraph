from fastmcp import FastMCP
from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.vectorstores import FAISS
from langchain_openai import OpenAIEmbeddings
import asyncio
from dotenv import load_dotenv

load_dotenv()

mcp = FastMCP("rag")

embeddings_model = OpenAIEmbeddings(model = "text-embedding-3-small")

document = PyPDFLoader("IBM_Report.pdf").load()
chunks = RecursiveCharacterTextSplitter(chunk_size = 1000, chunk_overlap = 200).split_documents(document)

retriever = FAISS.from_documents(chunks, embeddings_model).as_retriever()


@mcp.tool()
async def rag_function(query):
    """Retrieve relevant documents from vectorDB for the query"""
    response = await retriever.ainvoke(query)
    return "\n\n".join([doc.page_content for doc in response])

if __name__ == "__main__":
    mcp.run()