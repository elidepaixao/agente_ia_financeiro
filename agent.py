import os

from dotenv import load_dotenv
from google import genai
from tratamento import limpeza_dados

load_dotenv()
csv_path = os.getenv("CSV_PATH")
df = limpeza_dados(csv_path)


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

