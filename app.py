"""
NASA APOD Multi-Agent — interface Streamlit.
Permite ao usuário escolher entre 4 frameworks de agentes de IA e fazer perguntas
em linguagem natural sobre astronomia. O agente usa a NASA APOD API como tool.
"""

import re
from datetime import date
import streamlit as st
from agents import FRAMEWORKS, FRAMEWORK_DESCRIPTIONS, get_agent

st.set_page_config(
    page_title="NASA APOD Multi-Agent",
    page_icon="🔭",
    layout="centered",
)

# ── Sidebar ────────────────────────────────────────────────────────────────────
with st.sidebar:
    st.title("🔭 NASA APOD Agents")
    st.markdown("Faça perguntas sobre astronomia em linguagem natural.")

    framework = st.selectbox(
        "Escolha o framework de agente:",
        FRAMEWORKS,
        index=0,
    )
    st.caption(FRAMEWORK_DESCRIPTIONS[framework])

    st.divider()
    st.markdown("**LLM:** Groq · `llama-3.3-70b-versatile`")
    st.markdown("**API:** NASA APOD (gratuita)")

    if st.button("Limpar conversa"):
        st.session_state.messages = []
        st.rerun()

# ── Estado da sessão ───────────────────────────────────────────────────────────
if "messages" not in st.session_state:
    st.session_state.messages = []

if "last_framework" not in st.session_state:
    st.session_state.last_framework = framework

# Avisa se o usuário trocou de framework no meio da conversa
if st.session_state.last_framework != framework and st.session_state.messages:
    st.info(f"Framework alterado para **{framework}**. As próximas respostas usarão esse agente.")
st.session_state.last_framework = framework

# ── Histórico de mensagens ─────────────────────────────────────────────────────
URL_REGEX = re.compile(r'https?://\S+\.(?:jpg|jpeg|png|gif|webp)', re.IGNORECASE)

for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])
        if msg["role"] == "assistant" and msg.get("image_url"):
            st.image(msg["image_url"], use_container_width=True)

# ── Chama o agente se a última mensagem for do usuário (sem resposta ainda) ────
def _call_agent(question: str):
    with st.chat_message("assistant"):
        with st.spinner(f"Consultando via **{framework}**..."):
            try:
                run = get_agent(framework)
                contextualized = f"[Hoje é {date.today().isoformat()}] {question}"
                answer = run(contextualized)
            except Exception as e:
                answer = (
                    f"Erro ao executar o agente **{framework}**: `{e}`\n\n"
                    "Verifique se as dependências estão instaladas e as chaves de API configuradas."
                )

        st.markdown(answer)

        image_url = None
        urls = URL_REGEX.findall(answer)
        if urls:
            image_url = urls[0]
            st.image(image_url, use_container_width=True)

    st.session_state.messages.append({
        "role": "assistant",
        "content": answer,
        "image_url": image_url,
    })

if st.session_state.messages and st.session_state.messages[-1]["role"] == "user":
    _call_agent(st.session_state.messages[-1]["content"])

# ── Input do usuário ───────────────────────────────────────────────────────────
if question := st.chat_input("Faça uma pergunta sobre astronomia..."):
    st.session_state.messages.append({"role": "user", "content": question})
    with st.chat_message("user"):
        st.markdown(question)
    _call_agent(question)

# ── Tela inicial (sem mensagens) ───────────────────────────────────────────────
placeholder_questions = [
    "Qual é a foto astronômica de hoje?",
    "Me mostre a APOD de 25 de dezembro de 2020.",
    "Qual foi a primeira foto publicada pela NASA APOD?",
]

if not st.session_state.messages:
    st.markdown("### Exemplos de perguntas")
    for q in placeholder_questions:
        if st.button(q, use_container_width=True):
            st.session_state.messages.append({"role": "user", "content": q})
            st.rerun()
