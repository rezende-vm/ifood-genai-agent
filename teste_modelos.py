import os
from dotenv import load_dotenv
import google.generativeai as genai

# Carrega sua chave
load_dotenv()
api_key = os.getenv("GOOGLE_API_KEY")

if not api_key:
    print("ERRO: Chave não encontrada no arquivo .env")
else:
    print(f"Chave encontrada: {api_key[:5]}...") # Mostra só o começo para conferir
    
    try:
        genai.configure(api_key=api_key)
        print("\n=== MODELOS DISPONÍVEIS ===")
        # Lista todos os modelos que sua chave consegue ver
        for m in genai.list_models():
            if 'generateContent' in m.supported_generation_methods:
                print(f"- {m.name}")
    except Exception as e:
        print(f"\nErro ao conectar: {e}")