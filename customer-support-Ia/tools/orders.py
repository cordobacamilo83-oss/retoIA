from langchain_core.tools import tool


@tool
def procesar_reembolso(
    order_id: str,
    amount: float,
    reason: str,
) -> dict:
    """
    Procesa un reembolso para una orden.
    """

    return {
        "order_id": order_id,
        "amount": amount,
        "reason": reason,
        "status": "approved",
    }