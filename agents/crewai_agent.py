"""
Agente CrewAI — framework role-based (Agent + Task + Crew).
Conecta ao Groq via LiteLLM (string "groq/<model>").
Nota: cada chamada a run() cria um Crew novo — CrewAI foi projetado para execuções únicas.
"""

from datetime import date

from crewai import Agent, Task, Crew, Process
from crewai.tools import tool
from config import GROQ_MODEL
from tools.nasa_apod import get_apod


@tool("nasa_apod")
def nasa_apod_tool(
    apod_date: str = None,
    start_date: str = None,
    end_date: str = None,
    count: int = None,
) -> dict:
    """
    Busca a Astronomy Picture of the Day (APOD) da NASA.
    apod_date: data específica no formato YYYY-MM-DD (padrão: hoje).
    start_date / end_date: intervalo de datas YYYY-MM-DD.
    count: número de imagens aleatórias.
    """
    return get_apod(
        apod_date=apod_date,
        start_date=start_date,
        end_date=end_date,
        count=count,
    )


def run(question: str) -> str:
    astronomer = Agent(
        role="Especialista em Astronomia",
        goal=(
            f"A data de hoje é {date.today().isoformat()}. Use esta data exata para calcular datas "
            "relativas ('ontem', 'semana passada', etc.) — ignore qualquer estimativa baseada no seu treinamento. "
            "Responder perguntas sobre astronomia e a Astronomy Picture of the Day da NASA, "
            "usando a tool nasa_apod para buscar informações precisas."
        ),
        backstory=(
            "Você é um astrônomo apaixonado com décadas de experiência. "
            "Adora explicar fenômenos cósmicos de forma acessível e entusiasmada."
        ),
        tools=[nasa_apod_tool],
        llm=f"groq/{GROQ_MODEL}",
        verbose=False,
    )

    task = Task(
        description=question,
        expected_output=(
            "Uma resposta clara e detalhada em português sobre a pergunta do usuário, "
            "incluindo o título da imagem, a data e uma explicação do fenômeno astronômico. "
            "Se a APOD for uma imagem, inclua a URL exata (campo 'url' do resultado da tool) "
            "na resposta. Se houver múltiplas imagens, inclua apenas a URL da primeira. "
            "Se media_type for 'video', descreva em texto e não inclua URL de imagem."
        ),
        agent=astronomer,
    )

    crew = Crew(
        agents=[astronomer],
        tasks=[task],
        process=Process.sequential,
        verbose=False,
    )

    result = crew.kickoff()
    return str(result)
