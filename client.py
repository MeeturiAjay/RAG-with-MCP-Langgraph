from langgraph.graph import StateGraph, START, END
from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage, BaseMessage
from langgraph.prebuilt import tools_condition, ToolNode
from langchain_text_splitters import RecursiveCharacterTextSplitter
from typing import TypedDict, Annotated
from dotenv import load_dotenv
from langgraph.graph.message import add_messages
from langchain_mcp_adapters.client import MultiServerMCPClient
import asyncio

load_dotenv()


class RAGState(TypedDict):
    messages : Annotated[list[BaseMessage], add_messages]


async def main():

    model = ChatOpenAI(model = "gpt-4o-mini")
    
    def chat_node(state: RAGState):
        messages = state["messages"]

        response = llm_with_tools.invoke(messages)
        return {"messages": [response]}

    graph = StateGraph(RAGState)

    client = MultiServerMCPClient({
        "rag": {
            "command": "python",
            "args": ["rag_server.py"],
            "transport": "stdio"
        }
    })

    tools_list = await client.get_tools()
    tools = ToolNode(tools_list)
    llm_with_tools = model.bind_tools(tools_list)

    graph.add_node("chat", chat_node)
    graph.add_node("tools", tools)

    graph.add_edge(START, "chat")
    graph.add_conditional_edges("chat", tools_condition)
    graph.add_edge("tools", "chat")
    graph.add_edge("chat", END)

    workflow = graph.compile()

    initial_state = {"messages": [HumanMessage(content=input("Enter you query: "))]}
    response = await workflow.ainvoke(initial_state)
    
    print("response: ", response["messages"][-1].content)
    return response

if __name__ == "__main__":
    asyncio.run(main())