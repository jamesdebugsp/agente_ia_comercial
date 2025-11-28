import streamlit as st
import os
from dotenv import load_dotenv
from openai import OpenAI

# =========================
# CONFIG
# =========================
load_dotenv()
API_KEY = os.getenv("OPENAI_API_KEY")

if not API_KEY:
    st.error("❌ Chave da API não encontrada. Configure o arquivo .env")
    st.stop()

client = OpenAI(api_key=API_KEY)

# =========================
# UI
# =========================
st.set_page_config(page_title="Agente Comercial IA", layout="centered")
st.title("🤖 Agente Comercial IA")

if "messages" not in st.session_state:
    st.session_state.messages = []

# =========================
# CHAT HISTORY
# =========================
for msg in st.session_state.messages:
    st.chat_message(msg["role"]).write(msg["content"])

# =========================
# INPUT
# =========================
user_input = st.chat_input("Digite sua mensagem...")

# =========================
# PROCESSAMENTO
# =========================
if user_input:
    st.session_state.messages.append({"role": "user", "content": user_input})

    prompt = [
        {
            "role": "system",
            "content": "Você é um consultor comercial de automação e inteligência artificial. "
                       "Seu objetivo é entender o negócio do cliente, identificar gargalos "
                       "e oferecer soluções práticas com IA. "
                       "Você deve sempre conduzir a conversa para captar nome, contato e tipo de negócio."
        },
        *st.session_state.messages
    ]

    try:
        resposta = client.chat.completions.create(
            model="gpt-4.1-mini",
            messages=prompt
        )

        reply = resposta.choices[0].message.content

        st.session_state.messages.append({"role": "assistant", "content": reply})
        st.chat_message("assistant").write(reply)

    except Exception as e:
        st.error(f"Erro ao chamar a IA: {e}")
