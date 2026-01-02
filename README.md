# Assistente de IA para Gestão de Estoque
---
Este projeto é um **assistente inteligente para gestão de estoque**, desenvolvido em **Python com Streamlit**, que utiliza **modelos Gemini (Google Generative AI)** e **LangChain** para responder perguntas em linguagem natural sobre dados armazenados em um banco **SQLite**.

O sistema permite que o usuário faça perguntas como:

“Qual produto está com baixo estoque?”

“Quais itens tiveram mais saídas?”

“Preciso repor algum produto?”

E receba respostas **claras, organizadas e em português brasileiro.**
---

# Funcionalidades
---
📊 Consulta inteligente a banco de dados SQLite

🧠 Uso de modelos Gemini (Flash, Pro e Preview)

🔍 Interpretação automática de perguntas em linguagem natural

📈 Barra de progresso com porcentagem integrada

🗃️ Integração com SQL via LangChain SQL Toolkit

🎛️ Seleção dinâmica do modelo de IA

🖥️ Interface web simples e intuitiva com Streamlit
---

# Tecnologias Utilizadas
---
**Python 3.10+**

**Streamlit**

**LangChain**

**Google Generative AI (Gemini)**

**SQLite**

**python-decouple**
---

# Configuração do Ambiente
---
1️⃣ Clone o repositório
-> git clone https://github.com/kelver-web/assistente-estoque-ia.git
cd assistente-estoque-ia

2️⃣ Crie e ative um ambiente virtual
-> python -m venv venv  

-> source venv/bin/activate **Linux / macOS**  

-> venv\Scripts\activate **Windows**  

3️⃣ Instale as dependências
-> pip install -r requirements.txt  

4️⃣ Configure a chave da API do Google Gemini  

-> Crie um arquivo .env na raiz do projeto:  

    - cole esse trecho dentro dele -> GOOGLE_API_KEY=SUACHAVEAQUI
    - coloque sua chave de api do google genai.
    - A chave pode ser obtida em:
    - https://aistudio.google.com/
    - faça pesquisa de como criar uma, caso não tenha familiaridade.

▶️ Executando o Projeto  

-> streamlit run app.py  

-> O aplicativo estará disponível em:  

    - http://localhost:8501
---

# 🧠 Modelos Gemini Disponíveis
---
-> O usuário pode escolher o modelo diretamente pela interface:  

gemini-2.5-flash ⚡ (rápido e econômico)

gemini-2.5-flash-lite

gemini-2.5-pro

gemini-3-pro-preview

gemini-3-preview

-> Para uso diário e gratuito, recomenda-se:  

**gemini-2.5-flash**
---

# 📊 Banco de Dados
---
-> O sistema utiliza um banco SQLite (estoque.db), acessado via LangChain:  

Produtos

Quantidade em estoque

Entradas e saídas

Preços

Relatórios automáticos via IA

📌 O agente decide automaticamente quais consultas SQL executar, sem necessidade de SQL manual.
---

# 🧪 Exemplos de Perguntas
---
Quais produtos estão com estoque baixo?

Qual produto teve mais saídas este mês?

Preciso repor algum item urgentemente?

Me mostre um resumo geral do estoque
---

# 📈 Experiência do Usuário (UX)
---
O progresso exibido é estimado, pois o modelo não fornece progresso real

Certifique-se de que o arquivo estoque.db existe

Para bancos grandes, recomenda-se índices e otimização
---

# 🧑‍💻 Autor
---
Kelver Alves
Projeto **educacional** focado em **IA** aplicada a sistemas reais de gestão.
---
