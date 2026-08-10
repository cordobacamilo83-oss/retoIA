from state import AgentState

from llm import llm
from schemas import ClassificationResult
from prompts.triage_prompt import TRIAGE_SYSTEM_PROMPT

from langchain_core.messages import (
    SystemMessage,
    HumanMessage,
)


def triage_node(state: AgentState) -> AgentState:

    structured_llm = llm.with_structured_output(
        ClassificationResult
    )

    messages = [
        SystemMessage(
            content=TRIAGE_SYSTEM_PROMPT
        ),
        HumanMessage(
            content=state["user_input"]
        ),
    ]

    classification = structured_llm.invoke(
        messages
    )

    trace = list(state.get("trace", []))

    trace.append(
        f"Triage -> intent={classification.intent}, confidence={classification.confidence:.2f}"
    )

    return {
        **state,
        "classification": classification.model_dump(),
        "trace": trace,
    }