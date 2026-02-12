import streamlit as st
import requests

st.title("ChatBot com IA Local")

# Criando memória do chat
if "lista_mensagens" not in st.session_state:
    st.session_state["lista_mensagens"] = []

# Mostrar histórico
for mensagem in st.session_state["lista_mensagens"]:
    with st.chat_message(mensagem["role"]):
        st.write(mensagem["content"])

# Entrada do usuário
mensagem_usuario = st.chat_input("Digite sua mensagem...")

if mensagem_usuario:

    # Salvar mensagem do usuário
    st.session_state["lista_mensagens"].append(
        {"role": "user", "content": mensagem_usuario}
    )

    with st.chat_message("user"):
        st.write(mensagem_usuario)

    # Enviando para IA Local
    response = requests.post(
        "http://localhost:11434/api/generate",
        json={
            "model": "llama3",
            "prompt": mensagem_usuario,
            "stream": False
        }
    )

    resposta_ia = response.json()["response"]

    # Mostrar resposta
    with st.chat_message("assistant"):
        st.write(resposta_ia)

    # Salvar resposta
    st.session_state["lista_mensagens"].append(
        {"role": "assistant", "content": resposta_ia}
    )
