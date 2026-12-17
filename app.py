from tratamento import limpeza_dados
import streamlit as st

st.title("Assistente de Faturas de Cartão")
arquivo = st.file_uploader("Envie sua fatura em CSV", type="csv")

if arquivo is not None:
    df = limpeza_dados(arquivo)
    st.dataframe(df.head())