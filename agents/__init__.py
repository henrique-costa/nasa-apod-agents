"""
Factory de agentes — lazy imports para isolar conflitos de dependências.
Cada framework só é importado quando selecionado pelo usuário.
"""

from typing import Callable

FRAMEWORKS = ["Agno", "LangChain", "CrewAI", "SmolAgents"]

FRAMEWORK_DESCRIPTIONS = {
    "Agno": "Framework leve e Pythônico. Sem grafos, sem chains — Python puro.",
    "LangChain": "Ecossistema mais popular para apps LLM. Vasta documentação e integrações.",
    "CrewAI": "Framework role-based. Define agentes com papéis, objetivos e histórico.",
    "SmolAgents": "Minimalista da HuggingFace. O agente escreve código Python para chamar as tools.",
}


def get_agent(framework: str) -> Callable[[str], str]:
    if framework == "Agno":
        from agents.agno_agent import run
        return run
    elif framework == "LangChain":
        from agents.langchain_agent import run
        return run
    elif framework == "CrewAI":
        from agents.crewai_agent import run
        return run
    elif framework == "SmolAgents":
        from agents.smolagents_agent import run
        return run
    else:
        raise ValueError(f"Framework desconhecido: {framework}")
