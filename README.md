# Agente Financeiro com IA Generativa e Pandas

Agente de Inteligência Artificial em Python que analisa faturas de cartão de crédito em CSV, realiza limpeza e categorização automática com **Pandas** e utiliza **Function Calling (Tools)** com a API do **Google Gemini** para responder perguntas em linguagem natural com precisão matemática.

## Funcionalidades

- **Pipeline de Limpeza e Categorização (`tratamento.py`):**
  - Leitura de CSV com separador `;`, remoção de linhas vazias/rodapés e conversão de valores monetários (`R$`) para `float`.
  - Remoção de colunas pessoais/sensíveis antes da análise.
  - Classificação automática de estabelecimentos em categorias por meio de dicionário de regras (`minhas_regras` + `definir_categoria`).
- **Agente Conversacional no Terminal (`agent.py`):**
  - Sessão de chat contínua com memória (`client.chats.create`), mantendo o contexto entre perguntas.
  - **Tool `somar_compras_acima_de`:** Filtra e soma compras acima de um valor limite informado na pergunta.
  - **Tool `somar_por_estabelecimento`:** Busca e soma gastos por nome ou trecho do estabelecimento (case-insensitive).
  - **Tool `resumo_por_categoria`:** Agrupa e soma todas as compras positivas por categoria.
- **Interface Web Inicial (`app.py`):**
  - Aplicação em **Streamlit** que permite o upload de uma fatura `.csv` pelo navegador e exibe a tabela já limpa e categorizada, reutilizando o módulo `tratamento.py`.
- **Segurança e Organização:**
  - Credenciais e caminhos de arquivos isolados via variáveis de ambiente (`.env`).
  - `.gitignore` configurado para proteger chaves, ambiente virtual, dados reais e cache do Python (`__pycache__/`).

## Estrutura do Projeto

- `tratamento.py` — Módulo de ETL e categorização reutilizado pelo terminal e pela interface web.
- `agent.py` — Agente financeiro com as 3 Tools e chat contínuo no terminal.
- `app.py` — Interface web inicial com Streamlit para upload e visualização da fatura tratada.
- `fatura_exemplo.csv` — Base fictícia para testes sem exposição de dados reais.
- `.env.example` — Modelo de configuração das variáveis de ambiente.
- `requirements.txt` — Dependências do projeto.

## Tecnologias Utilizadas

- Python 3
- Pandas
- Google GenAI SDK (`gemini-3.5-flash-lite`)
- Streamlit
- Python-dotenv

## Como Executar Localmente

1. Clone o repositório e acesse a pasta do projeto:
   ```bash
   git clone [https://github.com/SEU-USUARIO/agente_ia_financeiro.git](https://github.com/SEU-USUARIO/agente_ia_financeiro.git)
   cd agente_ia_financeiro

## Próximos Passos

- Integrar o chat do Gemini e as Tools diretamente na interface **Streamlit**, com histórico de conversa visível na tela.
- Publicar a aplicação no **Streamlit Community Cloud** com a chave da API protegida via **Secrets** (sem exigir que o usuário informe a própria chave), além de limites simples de uso.
- Adicionar gráfico interativo de gastos por categoria na interface (`st.bar_chart`).
- Suportar layouts de CSV de múltiplos bancos, com detecção automática de separador (`,` ou `;`) e padronização de nomes de colunas.
- Implementar categorização híbrida: manter o dicionário de regras para estabelecimentos conhecidos e usar IA apenas para classificar lançamentos desconhecidos (`"Outros"`).
- Adicionar armazenamento histórico em banco de dados **SQL (SQLite)** para comparar faturas e evolução de gastos ao longo de vários meses.