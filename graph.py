from langgraph.graph import END, StateGraph

from state import CustomerSupportState

from agents.classifier import classify_intent
from agents.sales_agent import sales_agent
from agents.technical_agent import technical_agent
from agents.billing_agent import billing_agent
from agents.account_agent import account_agent
from agents.memory_agent import memory_agent
from agents.save_memory import save_memory
from agents.supervisor import supervisor

from human.approval import human_approval

builder = StateGraph(CustomerSupportState)

# ---------------- Nodes ----------------

builder.add_node("Classifier", classify_intent)
builder.add_node("Sales", sales_agent)
builder.add_node("Technical", technical_agent)
builder.add_node("Billing", billing_agent)
builder.add_node("Account", account_agent)
builder.add_node("Memory", memory_agent)
builder.add_node("Approval", human_approval)
builder.add_node("Supervisor", supervisor)
builder.add_node("SaveMemory", save_memory)

builder.set_entry_point("Classifier")


# ---------------- Router ----------------

def route(state):
    return state["intent"]


builder.add_conditional_edges(
    "Classifier",
    route,
    {
        "sales": "Sales",
        "technical": "Technical",
        "billing": "Billing",
        "account": "Account",
        "memory": "Memory",
    },
)

# ---------------- Edges ----------------

builder.add_edge("Sales", "Approval")
builder.add_edge("Technical", "Approval")
builder.add_edge("Billing", "Approval")
builder.add_edge("Account", "Approval")

builder.add_edge("Memory", "Supervisor")

builder.add_edge("Approval", "Supervisor")

builder.add_edge("Supervisor", "SaveMemory")

builder.add_edge("SaveMemory", END)

# DO NOT COMPILE HERE
graph_builder = builder