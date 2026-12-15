import os

import pandas as pd
from dotenv import load_dotenv
from google import genai

load_dotenv()
csv_path = os.getenv("CSV_PATH")
df = pd.read_csv(csv_path, sep=";")

#print(df.head(5))

# Limpeza de dados:

df = df.dropna(subset=["Data"])
#print(len(df))
#print(df.head().to_string())

df["Valor"] = df["Valor"].str.replace("R$", "", regex=False)
df["Valor"] = df["Valor"].str.replace(".", "", regex=False)
df["Valor"] = df["Valor"].str.replace(",", ".", regex=False)
df["Valor"] = df["Valor"].astype(float)

#print(df["Valor"].head())

#Definindo apenas as colunas que serão utilizadas
df = df[["Data", "Lançamento", "Parcelamento", "Valor"]]
#print(df.head())

# 1ª Tool: somar compras acima de determinado valor
def somar_compras_acima_de(limite: float):
    """Soma o valor das compras acima de um determinado limite."""
    altas = df[df["Valor"] > limite]
    total = altas["Valor"].sum()
    return f"O total de compras acima de R${limite:.2f} é R${total:.2f}."

# 2ª Tool: somar por estabelecimento
def somar_por_estabelecimento(termo: str):
    """ Soma os gastos de um estabelecimento ou termo na fatura"""
    achados = df[df["Lançamento"].str.contains(termo, case=False, na=False)]
    total = achados["Valor"].sum()
    return f"O total gasto com {termo} é R${total:.2f}."

#Conexão com o modelo de linguagem
ferramentas = [somar_compras_acima_de, somar_por_estabelecimento]

client = genai.Client()
duvida = input("Pergunte sobre sua fatura:")
resposta = client.models.generate_content(
    model="gemini-3.5-flash-lite", 
    contents=duvida, 
    config={"tools": ferramentas}
)
print(resposta.text)

