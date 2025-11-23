import streamlit as st
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import PromptTemplate
import os
from dotenv import load_dotenv

# Carrega a chave do arquivo .env
load_dotenv()

st.set_page_config(page_title="iFood CX GenAI", page_icon="🍔")

st.title("🍔 iFood Feedback Intelligence Agent")
st.markdown("Análise de reviews, extração de insights e geração de resposta automática.")

review_text = st.text_area("Cole a review do cliente aqui:", 
                            "O lanche chegou todo revirado e frio. Demorou mais de 1 hora. Péssima experiência, não peço mais!")

if st.button("Analisar Review"):
    # Configuração do Modelo GEMINI
    llm = ChatGoogleGenerativeAI(model="gemini-2.0-flash", temperature=0)

    template = """
    Você é um especialista em Customer Experience do iFood. Analise a seguinte avaliação de um cliente:
    
    Avaliação: "{review}"
    
    Sua tarefa é retornar APENAS um JSON com as seguintes chaves:
    1. "sentimento": (Positivo, Neutro, Negativo)
    2. "tags": (Lista de problemas ex: Atraso, Temperatura, Sabor, Embalagem)
    3. "resumo": (Uma frase curta resumindo o problema para o gerente)
    4. "resposta_sugerida": (Uma resposta empática e profissional para o cliente, oferecendo solução se necessário)
    5. "acao_recomendada": (O que o restaurante deve fazer para evitar isso no futuro)
    """
    
    prompt = PromptTemplate(template=template, input_variables=["review"])
    
    with st.spinner('Processando com Gen AI...'):
        # Conecta o Prompt ao Modelo
        chain = prompt | llm 
        response = chain.invoke({"review": review_text})
        
        st.subheader("🔍 Análise da IA")
        st.code(response.content, language='json')