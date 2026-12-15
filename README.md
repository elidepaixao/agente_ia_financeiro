# Agente Financeiro com IA Generativa e Pandas

Agente de Inteligência Artificial em Python que analisa faturas de cartão de crédito em CSV, realiza o tratamento dos dados com **Pandas** e utiliza **Function Calling (Tools)** com a API do **Google Gemini** para responder perguntas em linguagem natural com precisão matemática.

## Funcionalidades

- **Pipeline de Limpeza (ETL):** Leitura de CSV com separador `;`, remoção de linhas vazias/rodapés e conversão de valores monetários (`R$`) para `float`.
- **Tool `somar_compras_acima_de`:** Filtra e soma compras acima de um valor limite informado na pergunta.
- **Tool `somar_por_estabelecimento`:** Busca e soma gastos por nome ou trecho do estabelecimento (case-insensitive).
- **Segurança:** Credenciais e caminhos de arquivos isolados via variáveis de ambiente (`.env`).

## Tecnologias Utilizadas

- Python 3
- Pandas
- Google GenAI SDK (`gemini-3.5-flash-lite`)
- Python-dotenv

## Como Executar Localmente

1. Clone o repositório e acesse a pasta do projeto:
   git clone https://github.com/SEU-USUARIO/agente_ia_financeiro.git
   cd agente_ia_financeiro

2. Crie e ative o ambiente virtual:
   python -m venv venv
   .\venv\Scripts\activate

3. Instale as dependências:
   pip install -r requirements.txt

4. Crie um arquivo `.env` baseado no `.env.example` e adicione sua chave do Google AI Studio:
   GEMINI_API_KEY=sua_chave_aqui
   CSV_PATH=fatura_exemplo.csv

5. Execute o agente:
   python agent.py

## Próximos Passos (v2.0)

- Interface web interativa com **Streamlit** para upload de faturas pelo navegador.
- Padronizador de entrada para suportar layouts de múltiplos bancos.
- Categorização automática de estabelecimentos usando IA.