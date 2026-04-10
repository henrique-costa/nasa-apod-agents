"""
Agente SmolAgents (HuggingFace) — minimalista, gera código Python para chamar tools.
Usa OpenAIServerModel apontando para o endpoint OpenAI-compatible do Groq
(evita bug de system messages documentado no LiteLLMModel + Groq, issues #429 e #655).
"""

from datetime import date

from smolagents import CodeAgent, Tool, OpenAIServerModel
from config import GROQ_MODEL, GROQ_BASE_URL, GROQ_API_KEY
from tools.nasa_apod import get_apod


class ApodTool(Tool):
    name = "nasa_apod"
    description = (
        "Busca a Astronomy Picture of the Day (APOD) da NASA. "
        "Parâmetros opcionais: apod_date (YYYY-MM-DD), start_date, end_date, count (int). "
        "Sem parâmetros retorna a foto de hoje."
    )
    inputs = {
        "apod_date": {
            "type": "string",
            "description": "Data específica no formato YYYY-MM-DD. Opcional.",
            "nullable": True,
        },
        "start_date": {
            "type": "string",
            "description": "Início de intervalo de datas YYYY-MM-DD. Opcional.",
            "nullable": True,
        },
        "end_date": {
            "type": "string",
            "description": "Fim de intervalo de datas YYYY-MM-DD. Opcional.",
            "nullable": True,
        },
        "count": {
            "type": "integer",
            "description": "Número de imagens aleatórias. Opcional.",
            "nullable": True,
        },
    }
    output_type = "any"

    def forward(
        self,
        apod_date: str = None,
        start_date: str = None,
        end_date: str = None,
        count: int = None,
    ):
        return get_apod(
            apod_date=apod_date,
            start_date=start_date,
            end_date=end_date,
            count=count,
        )


_model = OpenAIServerModel(
    model_id=GROQ_MODEL,
    api_base=GROQ_BASE_URL,
    api_key=GROQ_API_KEY,
)

_agent = CodeAgent(
    tools=[ApodTool()],
    model=_model,
    system_prompt=(
        f"A data de hoje é {date.today().isoformat()}. Use esta data exata para calcular datas "
        "relativas ('ontem', 'semana passada', etc.) — ignore qualquer estimativa baseada no seu treinamento. "
        "Você é um especialista em astronomia. Use a tool nasa_apod para buscar "
        "informações sobre a Astronomy Picture of the Day da NASA. "
        "Responda em português, de forma clara e entusiasmada. "
        "Quando a APOD for uma imagem, sempre inclua a URL exata (campo 'url' do resultado) "
        "na sua resposta. Se houver múltiplas imagens, inclua apenas a URL da primeira. "
        "Se media_type for 'video', descreva o vídeo em texto e não inclua nenhuma URL de imagem."
    ),
)


def run(question: str) -> str:
    result = _agent.run(question)
    return str(result)
