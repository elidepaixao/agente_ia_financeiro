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

# Dicionário para categorias:
minhas_regras = {

"Saúde": ["farmacia", "seramm", "drogaria", "pague menos", "drogasil"],

"Transporte": ["posto", "uber", "zurich"],

"Casa": ["mercadolivre", "leroy", "karsten", "shopee", "marinaenxo", "magalu",
          "sousa", "ferreira costa", "samsung no itau"],

"Mercado": ["supermercado", "mercado", "padaria"],

"Restaurante": ["ifood", "restaurante", "lanchonete"],

"Vestuario": ["vestuario", "asics", "fila", "constance"],
}

def definir_categoria(nome):
    nome = str(nome).lower() 
    for categoria, palavras in minhas_regras.items():
        for palavra in palavras:
            if palavra in nome:
                return categoria
    return "Outros"

df["Categoria"] = df["Lançamento"].apply(definir_categoria)

# 1ª Tool: somar compras acima de determinado valor
def somar_compras_acima_de(limite: float):
    """Soma o valor das compras acima de um determinado limite."""
    acima = df[df["Valor"] > limite]
    total = acima["Valor"].sum()
    return f"O total de compras acima de R${limite:.2f} é R${total:.2f}."

# 2ª Tool: somar por estabelecimento
def somar_por_estabelecimento(estabelecimento: str):
    """ Soma os gastos de um estabelecimento ou termo na fatura"""
    achados = df[df["Lançamento"].str.contains(estabelecimento, case=False, na=False)]
    total = achados["Valor"].sum()
    return f"O total gasto com {estabelecimento} é R${total:.2f}."

# 3ª Tool: resumo por categoria
def resumo_por_categoria( ):
    """Retorna o total gasto agrupado por categoria"""
    compras = df[df["Valor"] > 0]
    resumo = compras.groupby("Categoria")["Valor"].sum( )
    return resumo.to_string( )

#Conexão com o modelo de linguagem
ferramentas = [somar_compras_acima_de, somar_por_estabelecimento, resumo_por_categoria]

client = genai.Client()
chat = client.chats.create(
    model="gemini-3.5-flash-lite", 
    config={"tools": ferramentas}
)

while True:
    duvida = input("Pergunte sobre sua fatura: (ou 'sair'): ")
    if duvida.lower() == "sair":
        break
    resposta = chat.send_message(duvida)
    print(resposta.text)

