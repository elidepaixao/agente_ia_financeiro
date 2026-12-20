from tratamento import limpeza_dados
import streamlit as st
from dotenv import load_dotenv
from google import genai

load_dotenv()

st.title("Assistente de Faturas de Cartão")
arquivo = st.file_uploader("Envie sua fatura em CSV", type="csv")

if arquivo is not None:
    df = limpeza_dados(arquivo)
    st.dataframe(df.head())
    pergunta = st.chat_input()
    if pergunta:
        client = genai.Client() # conexão
        chat = client.chats.create( # abre a conversa
        model="gemini-3.5-flash-lite"
        )
        resposta = chat.send_message(pergunta)
        st.write(resposta.text)

