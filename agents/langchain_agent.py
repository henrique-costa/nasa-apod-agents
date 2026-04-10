"""
Agente LangChain — ecossistema mais popular para apps com LLM.
Tool via @tool decorator; agente via create_tool_calling_agent + AgentExecutor.
"""

from datetime import date

from langchain_groq import ChatGroq
from langchain.agents import AgentExecutor, create_tool_calling_agent
from langchain.tools import tool
from langchain_core.prompts import ChatPromptTemplate
from config import GROQ_MODEL
from tools.nasa_apod import get_apod


@tool
def nasa_apod(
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


_llm = ChatGroq(model=GROQ_MODEL)
_tools = [nasa_apod]

_prompt = ChatPromptTemplate.from_messages([
    (
        "system",
        f"A data de hoje é {date.today().isoformat()}. Use esta data exata para calcular datas "
        "relativas ('ontem', 'semana passada', etc.) — ignore qualquer estimativa baseada no seu treinamento. "
        "Você é um especialista em astronomia. Use a tool nasa_apod para buscar "
        "informações sobre a Astronomy Picture of the Day da NASA. "
        "Responda em português, de forma clara e entusiasmada. "
        "Quando a APOD for uma imagem, sempre inclua a URL exata (campo 'url' do resultado) "
        "na sua resposta. Se houver múltiplas imagens, inclua apenas a URL da primeira. "
        "Se media_type for 'video', descreva o vídeo em texto e não inclua nenhuma URL de imagem.",
    ),
    ("human", "{input}"),
    ("placeholder", "{agent_scratchpad}"),
])

_agent = create_tool_calling_agent(_llm, _tools, _prompt)
_executor = AgentExecutor(agent=_agent, tools=_tools, verbose=False)


def run(question: str) -> str:
    result = _executor.invoke({"input": question})
    return result["output"]
