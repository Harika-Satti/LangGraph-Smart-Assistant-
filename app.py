from typing import TypedDict
from dotenv import load_dotenv

from langgraph.graph import (
    StateGraph,
    START,
    END
)

from langchain_groq import ChatGroq

load_dotenv()

# -----------------
# State
# -----------------

class AgentState(TypedDict):
    question: str
    answer: str

# -----------------
# LLM
# -----------------

llm = ChatGroq(
    model="llama-3.3-70b-versatile"
)

# -----------------
# Router
# -----------------

def router(state):

    question = state["question"]

    operators = ["+", "-", "*", "/", "%"]

    if any(op in question for op in operators):
        return "calculator"

    return "chat"

# -----------------
# Calculator Node
# -----------------

def calculator_node(state):

    try:
        result = eval(state["question"])

        return {
            "answer": f"Result = {result}"
        }

    except:
        return {
            "answer": "Invalid expression"
        }

# -----------------
# Chat Node
# -----------------

def chat_node(state):

    response = llm.invoke(
        state["question"]
    )

    return {
        "answer": response.content
    }

# -----------------
# Graph
# -----------------

builder = StateGraph(AgentState)

builder.add_node(
    "calculator",
    calculator_node
)

builder.add_node(
    "chat",
    chat_node
)

builder.add_conditional_edges(
    START,
    router
)

builder.add_edge(
    "calculator",
    END
)

builder.add_edge(
    "chat",
    END
)

graph = builder.compile()

# -----------------
# Chat Loop
# -----------------

if __name__ == "__main__":
    print("\nSmart Assistant Started")
    print("Type exit to quit\n")

    while True:
        user_input = input("You: ")

        if user_input.lower() == "exit":
            break

        result = graph.invoke(
            {
                "question": user_input,
                "answer": ""
            }
        )

        print("\nAI:", result["answer"])
        print()