import pandas as pd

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


def limpeza_dados(csv_path):
    df = pd.read_csv(csv_path, sep=";")
    df = df.dropna(subset=["Data"])
    df["Valor"] = df["Valor"].str.replace("R$", "", regex=False)
    df["Valor"] = df["Valor"].str.replace(".", "", regex=False)
    df["Valor"] = df["Valor"].str.replace(",", ".", regex=False)
    df["Valor"] = df["Valor"].astype(float)
    df = df[["Data", "Lançamento", "Parcelamento", "Valor"]]
    df["Categoria"] = df["Lançamento"].apply(definir_categoria)
    return df

    


