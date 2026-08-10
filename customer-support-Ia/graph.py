from langgraph.graph import StateGraph, START, END
from langgraph.prebuilt import ToolNode, tools_condition

from state import AgentState

from agents.triage import triage_node
from agents.rag import rag_node
from agents.agent import agent_node

from tools.orders import consultar_orden
from tools.refunds import procesar_reembolso


# ============================================================
# TOOLS
# ============================================================

tools = [
    consultar_orden,
    procesar_reembolso,
]

tool_node = ToolNode(tools)


# ============================================================
# CONSTRUCCIÓN DEL GRAFO
# ============================================================

workflow = StateGraph(AgentState)


# ============================================================
# NODOS
# ============================================================

workflow.add_node("triage", triage_node)
workflow.add_node("rag", rag_node)
workflow.add_node("agent", agent_node)
workflow.add_node("tools", tool_node)


# ============================================================
# FLUJO PRINCIPAL
# ============================================================

workflow.add_edge(START, "triage")

workflow.add_edge("triage", "rag")

workflow.add_edge("rag", "agent")


# ============================================================
# DECISIÓN DEL AGENTE
# ============================================================

workflow.add_conditional_edges(
    "agent",
    tools_condition,
    {
        "tools": "tools",
        "__end__": END,
    },
)


# ============================================================
# DESPUÉS DE EJECUTAR UNA TOOL
# VOLVEMOS AL AGENTE
# ============================================================

workflow.add_edge("tools", "agent")


# ============================================================
# COMPILACIÓN
# ============================================================

graph = workflow.compile() 