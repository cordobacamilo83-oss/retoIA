from pydantic import BaseModel, Field


class ClassificationResult(BaseModel):
    intent: str = Field(
        description="Intento detectado del usuario"
    )

    confidence: float = Field(
        ge=0,
        le=1,
        description="Nivel de confianza entre 0 y 1"
    )

    reasoning: str = Field(
        description="Breve justificación de la clasificación"
    ) 


class RefundRequest(BaseModel):
    order_id: str = Field(
        description="Identificador de la orden"
    )

    amount: float = Field(
        gt=0,
        description="Monto del reembolso"
    )

    reason: str = Field(
        min_length=3,
        description="Motivo del reembolso"
    )


class OrderRequest(BaseModel):
    order_id: str = Field(
        min_length=1,
        description="Identificador de la orden"
    )