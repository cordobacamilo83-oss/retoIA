from state import AgentState
from rag.retriever import retrieve_context


def rag_node(state: AgentState) -> AgentState:
    """
    Recupera contexto desde ChromaDB
    y lo agrega al estado.
    """

    context = retrieve_context(
        state["user_input"]
    )

    trace = list(state.get("trace", []))

    trace.append(
        "RAG -> contexto recuperado desde ChromaDB"
    )

    return {
        **state,
        "retrieved_context": context,
        "trace": trace,
    }