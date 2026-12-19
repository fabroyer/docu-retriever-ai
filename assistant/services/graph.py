from typing import TypedDict

from assistant.services.rag import rag_chain, llm
from assistant.services.tools import get_document_info

from langgraph.graph import StateGraph, START, END
from langchain_core.prompts import ChatPromptTemplate

# Prompt for question classification
classification_prompt = ChatPromptTemplate.from_template("""
You are a classifier for a document-answering assistant.
Determine if the user's question is related to the content of the indexed documents.

Return "document" if the question concerns the content of the indexed documents.
Return "conversation" if the question concerns the previous messages.
Return "metadata" if the question concerns document information, such as the number or names of indexed documents.
Return "irrelevant" if the question does not concern the documents or the previous conversation.

Question: {question}
Conversation history: {chat_history}

Return only one category : document, conversation, metadata or irrelevant.
""")

# Define a dictionary structure with predefined keys and value types.
class GraphState(TypedDict):
    question: str
    chat_history: str
    answer: str
    category: str

def generate_answer(state: GraphState):
    """Generate an answer using the RAG chain"""

    answer = rag_chain.invoke({
        "question": state["question"],
        "chat_history": state["chat_history"],
    })

    # Update state
    return {"answer": answer}

def classify_question(state: GraphState):
    """Classify a question"""

    # format_messages: format the prompt variables into a list of LangChain messages.
    messages = classification_prompt.format_messages(
        question=state["question"],
        chat_history=state["chat_history"],
    )
    response = llm.invoke(messages)

    return {"category": response.content.strip()}

# We don't use bind_tools anywhere because it's the graph and not the LLM who decide if a tool is needed.
def get_metadata(state: GraphState):
    """Retrieve indexed documents metadata."""

    # Empty dictionary because the tool requires an input
    result = get_document_info.invoke({})

    return {"answer": result}

def irrelevant_question(state: GraphState):
    """Answer irrelevant questions"""

    return {"answer": "Your question is outside the scope of the indexed documents"}

def route_question(state: GraphState):
    """Route the question based on its category"""

    category = state["category"].strip().lower()

    if category in ("document", "conversation"):
        return "generate_answer"

    if category == "metadata":
        return "get_metadata"

    return "irrelevant_question"

# Create the graph
graph = StateGraph(GraphState)

graph.add_node("classify_question", classify_question)
graph.add_node("generate_answer", generate_answer)
graph.add_node("get_metadata", get_metadata)
graph.add_node("irrelevant_question", irrelevant_question)

graph.add_edge(START, "classify_question")
graph.add_conditional_edges(
    "classify_question",
    route_question,
    {"generate_answer": "generate_answer",
     "get_metadata": "get_metadata",
     "irrelevant_question": "irrelevant_question",}
)
graph.add_edge("generate_answer", END)
graph.add_edge("get_metadata", END)
graph.add_edge("irrelevant_question", END)

graph = graph.compile()

# Default to None prevent an error with join().
def run(question: str, chat_history: list = None):
    """Run the RAG"""

    if chat_history is None:
        chat_history = []

    history = "\n".join(chat_history)

    # Run the graph
    result = graph.invoke({
        "question": question,
        "chat_history": history,
        "answer": "",
        "category": "",
    })


    return result["answer"]
