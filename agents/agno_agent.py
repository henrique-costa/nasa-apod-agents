"""
Agente Agno — framework leve e Pythônico.
Tool definida como FunctionTool; modelo conectado ao Groq nativamente.
"""

from datetime import date

from agno.agent import Agent
from agno.models.groq import Groq
from agno.tools import tool
from config import GROQ_MODEL
from tools.nasa_apod import get_apod


@tool
def _apod_tool(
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


_agent = Agent(
    model=Groq(id=GROQ_MODEL),
    tools=[_apod_tool],
    description=(
        f"A data de hoje é {date.today().isoformat()}. Use esta data exata para calcular datas "
        "relativas ('ontem', 'semana passada', etc.) — ignore qualquer estimativa baseada no seu treinamento. "
        "Você é um especialista em astronomia. Use a tool nasa_apod para buscar "
        "informações sobre a Astronomy Picture of the Day da NASA. "
        "Responda em português, de forma clara e entusiasmada. "
        "Quando a APOD for uma imagem, sempre inclua a URL exata (campo 'url' do resultado) "
        "na sua resposta. Se houver múltiplas imagens, inclua apenas a URL da primeira. "
        "Se media_type for 'video', descreva o vídeo em texto e não inclua nenhuma URL de imagem."
    ),
    markdown=False,
)


def run(question: str) -> str:
    response = _agent.run(question)
    return response.content
