from graph import graph


initial_state = {
    # Identificación
    "session_id": "session-001",
    "user_id": "user-001",

    # Entrada del usuario
    "user_input": "Quiero un reembolso porque mi producto llegó dañado.",
    "conversation_history": [],

    # Clasificación
    "classification": {
        "intent": "",
        "confidence": 0.0,
        "reasoning": ""
    },

    # RAG
    "retrieved_context": "",

    # Herramientas
    "selected_tool": None,
    "tool_result": None,

    # Supervisor
    "next_agent": None,

    # Seguridad
    "requires_human_approval": False,

    # Observabilidad
    "trace": [],

    # Salida
    "final_response": ""
}


if __name__ == "__main__":

    result = graph.invoke(initial_state)

    print("\n======== ESTADO FINAL ========\n")

    for key, value in result.items():
        print(f"{key}: {value}")