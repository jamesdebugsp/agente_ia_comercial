import os
from dotenv import load_dotenv
from openai import OpenAI

# Carrega a chave do arquivo .env
load_dotenv()
api_key = os.getenv("OPENAI_API_KEY")

if not api_key:
    print("ERRO: Variável OPENAI_API_KEY não definida no .env")
    exit()

client = OpenAI(api_key=api_key)

print("Agente IA iniciado. Digite 'sair' para encerrar.")

while True:
    pergunta = input("Você: ")

    if pergunta.lower() == "sair":
        break

    try:
        resposta = client.chat.completions.create(
            model="gpt-4.1-mini",
            messages=[
                {"role":"system","content":"Você é um agente comercial especialista em conversão."},
                {"role":"user","content":pergunta}
            ]
        )
        print("IA:", resposta.choices[0].message.content)
    except Exception as e:
        print("Erro ao chamar OpenAI:", e)

