# 🔭 NASA APOD Multi-Agent

A Streamlit chatbot that lets you explore NASA's **Astronomy Picture of the Day (APOD)** using natural language — powered by four different AI agent frameworks running the same underlying LLM (Llama 3.3-70b via Groq).

The project is designed as a **hands-on comparison** of popular Python agent frameworks: Agno, LangChain, CrewAI, and SmolAgents. Each framework implements the same capability — querying the NASA APOD API — through its own architectural style, so you can observe the differences in behavior, verbosity, and reasoning style side by side.

---

## Features

- **Natural language queries** — ask in plain Portuguese (or English) about any astronomical photo, date, or topic
- **Four interchangeable agent backends** — switch frameworks in real time via the sidebar without restarting the app
- **Image rendering** — when an agent returns an image URL, it is automatically displayed below the response
- **Date-aware reasoning** — the agents correctly compute relative dates ("yesterday", "last week", "10 days ago") anchored to the actual current date, not the model's training cutoff
- **Date range queries** — ask for multiple APODs over a date range or request a set of random images
- **Video handling** — when the APOD of the day is a video (YouTube embed), the agent describes it in text without attempting to render an image
- **Conversation history** — full chat history is preserved within the session per framework
- **Framework switcher** — the UI warns you when you change frameworks mid-conversation
- **HTTP request inspection** — compatible with `httpdbg` to intercept and inspect the exact requests sent to the NASA API during development
- **Graceful error handling** — invalid dates, future dates, pre-1995 dates, and API errors are returned as descriptive messages

---

## Agent Frameworks

| Framework | Style | Agent Lifecycle |
|-----------|-------|----------------|
| **Agno** | Lightweight, Pythonic — no graphs, no chains | Singleton (created once at import) |
| **LangChain** | Most popular LLM ecosystem, rich integrations | Singleton (created once at import) |
| **CrewAI** | Role-based — agents have a role, goal, and backstory | New instance per query |
| **SmolAgents** | Minimalist (HuggingFace) — agent writes Python code to call tools | Singleton (created once at import) |

All four frameworks use the same LLM (`llama-3.3-70b-versatile` via Groq) and call the same underlying tool function (`tools/nasa_apod.py`).

---

## Project Structure

```
nasa-apod-agents/
│
├── app.py                      # Streamlit UI — chat interface, framework selector,
│                               # image renderer, session state management
│
├── config.py                   # API keys (from .env) and shared constants:
│                               # GROQ_MODEL, GROQ_BASE_URL, NASA_APOD_URL
│
├── requirements.txt            # All dependencies with version constraints
├── .env.example                # Template for environment variables
│
├── agents/
│   ├── __init__.py             # Factory with lazy imports — get_agent(framework) → run fn
│   ├── agno_agent.py           # Agno: Agent + @tool decorator
│   ├── langchain_agent.py      # LangChain: ChatGroq + create_tool_calling_agent + AgentExecutor
│   ├── crewai_agent.py         # CrewAI: Agent + Task + Crew (recreated per run)
│   └── smolagents_agent.py     # SmolAgents: CodeAgent + OpenAIServerModel + Tool subclass
│
└── tools/
    ├── __init__.py
    └── nasa_apod.py            # Pure function get_apod() — shared by all agents
                                # Handles validation, HTTP request, response cleaning
```

---

## How It Works

todo
