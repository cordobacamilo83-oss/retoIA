from langchain_core.messages import HumanMessage

from state import AgentState
from llm import llm

from tools.orders import consultar_orden
from tools.refunds import procesar_reembolso


tools = [
    consultar_orden,
    procesar_reembolso,
]

llm_with_tools = llm.bind_tools(tools)


def agent_node(state: AgentState) -> AgentState:

    messages = list(state.get("messages", []))

    if not messages:
        messages.append(
            HumanMessage(
                content=state["user_input"]
            )
        )

    response = llm_with_tools.invoke(messages)

    messages.append(response)

    trace = list(state.get("trace", []))

    trace.append(
        "Agent -> LLM evaluó si necesitaba una Tool"
    )

    return {
        **state,
        "messages": messages,
        "trace": trace,
    }