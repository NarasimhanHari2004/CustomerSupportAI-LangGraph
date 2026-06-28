from typing import TypedDict, List


class CustomerSupportState(TypedDict):
    customer_name: str

    query: str

    intent: str

    retrieved_context: str

    response: str

    requires_approval: bool

    approval_status: str

    conversation_history: List[str]