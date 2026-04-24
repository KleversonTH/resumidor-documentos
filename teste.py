import requests

API_KEY = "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"

def resumir_documento(texto):
    response = requests.post(
        url="https://openrouter.ai/api/v1/chat/completions",
        headers={
            "Authorization": f"Bearer {API_KEY}",
        },
        json={
            "model": "google/gemma-3-4b-it:free",
            "messages": [
                {
                    "role": "user",
                    "content": f"""Resuma o seguinte texto em 3 partes:
1. Todas as datas mencionadas
2. Todos os valores em reais
3. Nomes das partes envolvidas

Texto:
{texto}"""
                }
            ]
        }
    )
    return response.json()["choices"][0]["message"]["content"]

# Cole qualquer texto aqui para resumir
import tkinter as tk
from tkinter import filedialog

root = tk.Tk()
root.withdraw()
caminho = filedialog.askopenfilename(title="Escolha o arquivo", filetypes=[("Arquivos de texto", "*.txt")])

with open(caminho, "r", encoding="utf-8") as f:
    texto = f.read()

resultado = resumir_documento(texto)
print(resultado)