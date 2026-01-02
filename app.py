import os
import time

import decouple
from langchain_core.prompts import PromptTemplate
from langchain_classic import hub
from langchain_classic.agents import create_react_agent, AgentExecutor
from langchain_community.utilities.sql_database import SQLDatabase
from langchain_community.agent_toolkits.sql.toolkit import SQLDatabaseToolkit
from langchain_google_genai import ChatGoogleGenerativeAI
import streamlit as st

os.environ["GOOGLE_API_KEY"] = decouple.config("GOOGLE_API_KEY")


st.set_page_config(
    page_title="Assistente de IA para Estoque",
    page_icon="🚀",
)

st.header("Assistente de Estoque")

model_options = [
    'gemini-3-pro-preview',
    "gemini-2.5-flash",
    'gemini-2.5-flash-lite',
    'gemini-2.5-pro',
    "gemini-3-pro-preview",
    "gemini-3-preview",
]

selected_model = st.sidebar.selectbox(
    label="Selecione o modelo de IA",
    options=model_options,
)

st.sidebar.markdown(
    """### Sobre"""
)
st.sidebar.markdown(
    """Este aplicativo utiliza modelos avançados de IA para auxiliar na gestão de estoque, fornecendo insights e recomendações baseadas em dados."""
)

st.write('Faça perguntas sobre gestão de estoque e receba respostas inteligentes!')
user_question = st.text_input('O que deseja saber sobre o estoque?')


model = ChatGoogleGenerativeAI(
    model=selected_model,
    temperature=0.0
)

db = SQLDatabase.from_uri("sqlite:///estoque.db")
toolkit = SQLDatabaseToolkit(db=db, llm=model)

system_massage = hub.pull('hwchase17/react')

agent = create_react_agent(
    llm=model,
    tools=toolkit.get_tools(),
    prompt=system_massage,
)

agent_executor = AgentExecutor(
    agent=agent,
    tools=toolkit.get_tools(),
    verbose=True,
)

prompt = """
Use as ferramentas necessárias para responder as perguntas relacionadas ao estoque de produtos.
Você fornecerá insights sobre produto, preços, reposição de estoque e relatórios conforme solicitado,
pelo usuário.
A resposta finala deve ter uma formatação amigável e fácil de entender.
Sempre respostas em português brasileiro.
Pergunta: {q}
"""

prompt_template = PromptTemplate.from_template(prompt)

try:
    if st.button('Pergunta'):
        if user_question:
            progress = st.progress(0, text="0% concluído")
            time.sleep(0.5)
            porcent = st.empty()
            status = st.empty()

            status.text("Formatando pergunta...")
            formated_prompt = prompt_template.format(q=user_question)
            progress.progress(30, text="30% concluído")
            time.sleep(0.5)

            status.text("Consultando o banco de dados...")
            output = agent_executor.invoke({"input": formated_prompt})
            progress.progress(70)
            
            status.text("Exibindo resposta...")
            st.markdown(output.get('output'))
            progress.progress(100, text="100% concluído")
            
            status.empty()

        else:
            st.warning("Por favor, insira uma pergunta.")
except Exception as e:
    st.error(f"Ocorreu um erro: {e}")
