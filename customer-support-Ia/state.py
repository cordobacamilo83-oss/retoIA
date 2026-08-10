from typing import TypedDict, Optional, Any
from typing import Any

class ClassificationResult(TypedDict):
    intent: str
    confidence: float
    reasoning: str


class AgentState(TypedDict):
    # Identificación
    session_id: str
    user_id: str

    # Entrada del usuario
    user_input: str
    conversation_history: list[dict]

    # Resultado del triage
    classification: ClassificationResult

    # Contexto RAG
    retrieved_context: str

    # Herramientas
    selected_tool: Optional[str]
    tool_result: Optional[Any]

    # Orquestación
    next_agent: Optional[str]

    # Seguridad
    requires_human_approval: bool

    # Observabilidad
    trace: list[str]

    # Respuesta final
    final_response: str

    messages: list[Any]