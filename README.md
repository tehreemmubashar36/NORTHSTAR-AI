# ✈️ NORTHSTAR
### Multi-Agent Intelligent Travel Planning System

NORTHSTAR is an AI-powered travel planning application built with Python, Streamlit, LangGraph, Google Gemini, and the Model Context Protocol (MCP).

It uses specialized AI agents to collaboratively research travel requirements, develop a personalized itinerary, and present the proposed plan for human review and approval.

## Features

- **Multi-Agent Architecture:** Specialized agents for destination, accommodation, transportation, activities, and itinerary synthesis.
- **LangGraph Orchestration:** State-based workflow coordinating the travel-planning process.
- **Supervisor Agent:** Creates a delegation and execution plan for specialist agents.
- **MCP Integration:** Connects the workflow to local travel intelligence tools through a FastMCP server.
- **Travel Intelligence Tools:**
  - Destination guide
  - Trip budget estimation
  - Packing checklist generation
- **Input Guardrails:** Validates travel requirements and blocks selected unsafe requests.
- **Output Guardrails:** Checks generated travel plans for selected inconsistencies and unsupported booking claims.
- **Human-in-the-Loop (HITL):** Allows users to review, edit, approve, or reject generated itineraries.
- **Checkpointing:** Uses LangGraph MemorySaver to preserve workflow state during human review.
- **Streamlit Interface:** Interactive travel-planning experience with a dark visual design.

## System Architecture

```text
                 USER
                  |
                  v
          STREAMLIT INTERFACE
                  |
                  v
          INPUT GUARDRAILS
                  |
                  v
           SUPERVISOR AGENT
                  |
                  v
             MCP RESEARCH
                  |
          +-------+-------+
          |               |
          v               v
    DESTINATION      ACCOMMODATION
       AGENT             AGENT
          |               |
          +-------+-------+
                  |
          +-------+-------+
          |               |
          v               v
    TRANSPORTATION     ACTIVITIES
       AGENT             AGENT
          |               |
          +-------+-------+
                  |
                  v
          CHIEF TRAVEL
          SYNTHESIS AGENT
                  |
                  v
          HUMAN REVIEW
          APPROVE / EDIT / REJECT
                  |
                  v
          OUTPUT GUARDRAILS
                  |
                  v
          FINAL RESULT
```

## Technology Stack

| Technology | Purpose |
|---|---|
| Python 3.12+ | Application development |
| Streamlit | User interface |
| LangGraph | Agent workflow orchestration |
| LangChain | LLM and agent integration |
| Google Gemini | Language model |
| Model Context Protocol (MCP) | External tool integration |
| FastMCP | Local MCP server |
| uv | Python environment and dependency management |

## Project Structure

```text
Multi-Agent-AI-System/
│
├── agents/
│   ├── travel_agents.py
│   ├── supervisor.py
│   ├── guardrails.py
│   ├── human_review.py
│   └── mcp_tools.py
│
├── graph/
│   └── workflow.py
│
├── mcp_server/
│   └── server.py
│
├── app.py
├── pyproject.toml
├── uv.lock
├── .gitignore
└── README.md
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/tehreemmubashar36/NORTHSTAR-AI.git
cd NORTHSTAR-AI
```

### 2. Install dependencies

Install uv if it is not already available, then run:

```bash
uv sync
```

### 3. Configure environment variables

Create a `.env` file in the project root:

```env
GOOGLE_API_KEY=your_google_api_key
```

Keep your API key private. Never commit `.env` to GitHub.

### 4. Run the application

```bash
uv run streamlit run app.py
```

Streamlit will provide a local URL, normally:

```text
http://localhost:8501
```

## Workflow

1. The user submits travel requirements through the Streamlit interface.
2. Input guardrails validate the request.
3. The Supervisor prepares the specialist execution plan.
4. MCP tools provide destination information, budget estimates, and packing guidance.
5. Specialized agents research different aspects of the journey.
6. The Chief Travel Synthesis Agent combines the findings into a complete itinerary.
7. The Human-in-the-Loop stage pauses execution for user review.
8. The user can edit and approve or reject the proposed itinerary.
9. The workflow resumes and applies output guardrails before returning the final result.

## Important Implementation Notes

- The Supervisor currently prepares the execution plan, while specialist agents execute in a fixed sequence.
- MCP tools provide planning estimates and information; the application does not make actual bookings or purchases.
- Travel prices and availability must be independently verified before booking.
- LangGraph MemorySaver provides in-memory checkpointing and does not persist workflow state across application restarts.
- Guardrails are rule-based checks and are not a complete security system.
- LangSmith tracing is not configured.

## Project Status

The core NORTHSTAR workflow has been implemented and tested, including:

- Multi-agent itinerary generation
- MCP tool discovery and execution
- Supervisor orchestration
- Input and output guardrails
- Human approval and rejection
- Itinerary editing and workflow resumption

## Author

**Inshara Batool**

GitHub: [Inshara-batool](https://github.com/Inshara-batool)

---

*NORTHSTAR — Intelligent Travel Planning Through Collaborative AI Agents.*
