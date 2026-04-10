"""
Função pura de acesso à NASA APOD API.
Todos os agentes wrappam esta função — lógica de negócio em um único lugar.
"""

from datetime import date, datetime
import requests
from config import NASA_API_KEY, NASA_APOD_URL

APOD_FIRST_DATE = date(1995, 6, 16)


def get_apod(
    apod_date: str | None = None,
    start_date: str | None = None,
    end_date: str | None = None,
    count: int | None = None,
) -> dict | list:
    """
    Busca a Astronomy Picture of the Day (APOD) da NASA.

    Args:
        apod_date: Data no formato YYYY-MM-DD. Padrão: hoje.
        start_date: Início de um intervalo de datas (YYYY-MM-DD).
        end_date: Fim de um intervalo de datas (YYYY-MM-DD). Padrão: hoje.
        count: Número de imagens aleatórias a retornar.

    Returns:
        dict com os campos: title, date, explanation, url, hdurl, media_type, copyright.
        list de dicts quando start_date/end_date ou count são fornecidos.
        dict com chave 'error' em caso de falha.
    """
    if apod_date:
        try:
            parsed = datetime.strptime(apod_date, "%Y-%m-%d").date()
        except ValueError:
            return {"error": f"Data inválida: '{apod_date}'. Use o formato YYYY-MM-DD."}
        if parsed < APOD_FIRST_DATE:
            return {
                "error": (
                    f"A APOD só existe a partir de {APOD_FIRST_DATE} (16 de junho de 1995). "
                    f"A data '{apod_date}' é anterior a isso."
                )
            }
        if parsed > date.today():
            return {"error": f"A data '{apod_date}' é no futuro. Escolha uma data até hoje."}

    params: dict = {"api_key": NASA_API_KEY}
    if apod_date:
        params["date"] = apod_date
    if start_date:
        params["start_date"] = start_date
    if end_date:
        params["end_date"] = end_date
    if count:
        params["count"] = count

    try:
        response = requests.get(NASA_APOD_URL, params=params, timeout=30)
        response.raise_for_status()
    except requests.exceptions.HTTPError as e:
        try:
            msg = response.json().get("msg", str(e))
        except Exception:
            msg = str(e)
        return {"error": f"Erro da NASA API: {msg}"}
    except requests.exceptions.RequestException as e:
        return {"error": f"Falha de conexão com a NASA API: {e}"}

    data = response.json()

    def _clean(item: dict) -> dict:
        return {
            "title": item.get("title", ""),
            "date": item.get("date", ""),
            "explanation": item.get("explanation", ""),
            "url": item.get("url", ""),
            "hdurl": item.get("hdurl", ""),
            "media_type": item.get("media_type", "image"),
            "copyright": item.get("copyright", "NASA"),
        }

    if isinstance(data, list):
        return [_clean(item) for item in data]
    return _clean(data)
