# AI-Powered Customer Support Automation System using LangGraph

## Project Overview

This project implements an **AI-Powered Customer Support Automation System** using **LangGraph**, **LangChain**, **RAG (Retrieval-Augmented Generation)**, **SQLite Memory**, and **Human-in-the-Loop Approval**.

The system automates customer support by identifying customer intent, routing requests to specialized support agents, retrieving relevant information from company documents, maintaining conversation history, and escalating sensitive requests for human approval.

---

## Features

* Intent Classification
* Conditional Routing using LangGraph
* Specialized Support Agents

  * Sales Support
  * Technical Support
  * Billing Support
  * Account Support
* Retrieval-Augmented Generation (RAG)
* SQLite-based Conversation Memory
* Human-in-the-Loop Approval
* Supervisor Agent
* Final Response Generation

---

## Technologies Used

* Python 3.14
* LangGraph
* LangChain
* Ollama (Llama 3.2)
* ChromaDB
* HuggingFace Embeddings
* SQLite
* VS Code

---

## Project Structure

```text
CustomerSupportAI/
│
├── agents/
│   ├── classifier.py
│   ├── sales_agent.py
│   ├── technical_agent.py
│   ├── billing_agent.py
│   ├── account_agent.py
│   ├── memory_agent.py
│   ├── save_memory.py
│   └── supervisor.py
│
├── rag/
│   ├── ingest.py
│   ├── retriever.py
│   └── vector_store.py
│
├── human/
│   └── approval.py
│
├── memory/
│   └── sqlite_memory.py
│
├── docs/
│   ├── company_policy.txt
│   ├── pricing_guide.txt
│   ├── technical_manual.txt
│   └── faq.txt
│
├── database/
│   └── memory.db
│
├── app.py
├── graph.py
├── state.py
├── llm.py
├── requirements.txt
└── README.md
```

---

## Workflow

1. Customer submits a query.
2. Intent Classifier identifies the request type.
3. LangGraph routes the query to the appropriate support agent.
4. RAG retrieves relevant information from the knowledge base.
5. Sensitive requests are sent for Human Approval.
6. Supervisor reviews the response.
7. SQLite stores conversation history.
8. Final response is returned to the customer.

---

## Supported Departments

| Department | Purpose                                                |
| ---------- | ------------------------------------------------------ |
| Sales      | Pricing, subscription plans, product information       |
| Technical  | Application errors, login, installation, configuration |
| Billing    | Payment, invoices, refunds                             |
| Account    | Password reset, profile update, account management     |

---

## Human-in-the-Loop Requests

The following requests require supervisor approval:

* Refund Requests
* Subscription Cancellation
* Account Closure
* Compensation Requests
* Escalation to Management

---

## Knowledge Base

The RAG pipeline uses the following documents:

* Company Policy
* Pricing Guide
* Technical Manual
* FAQ

---

## Installation

### Clone the repository

```bash
git clone <repository-url>
cd CustomerSupportAI
```

### Create virtual environment

```bash
python -m venv .venv
```

### Activate virtual environment

Windows

```bash
.venv\Scripts\activate
```

### Install dependencies

```bash
pip install -r requirements.txt
```

### Create the Vector Database

```bash
python -m rag.ingest
```

### Run the Project

```bash
python app.py
```

---

## Sample Queries

### Sales

```
What are the pricing plans available for your software?
```

### Account

```
I forgot my account password.
```

### Technical

```
My application crashes whenever I upload a file.
```

### Billing

```
I need a refund for my annual subscription.
```

### Memory

```
What was my previous support issue?
```

---

## Assignment Tasks Completed

| Task                  | Status    |
| --------------------- | --------- |
| LangGraph Workflow    | Completed |
| State Management      | Completed |
| Intent Classification | Completed |
| Conditional Routing   | Completed |
| Specialized Agents    | Completed |
| RAG Integration       | Completed |
| SQLite Memory         | Completed |
| Human-in-the-Loop     | Completed |
| Supervisor Agent      | Completed |
| Demonstration         | Completed |

---

## Future Improvements

* Replace rule-based intent classification with LLM-based classification.
* Integrate a real company knowledge base.
* Add authentication for customers.
* Deploy using FastAPI and Docker.
* Build a web interface using Streamlit or React.

---

## Author

**Narasimhan Hari**

M.Tech – Computer Science and Engineering (AI & ML)

Vellore Institute of Technology (VIT)
