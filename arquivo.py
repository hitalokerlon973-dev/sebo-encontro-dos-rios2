import json
import os

CAMINHO_ARQUIVO = "dados/livros.json"
CAMINHO_VENDAS = "dados/vendas.json"


def salvar_livros(livros):
    os.makedirs("dados", exist_ok=True)

    with open(CAMINHO_ARQUIVO, "w", encoding="utf-8") as arquivo:
        json.dump(livros, arquivo, ensure_ascii=False, indent=4)


def carregar_livros():
    if not os.path.exists(CAMINHO_ARQUIVO):
        return []
    try:
        with open(CAMINHO_ARQUIVO, "r", encoding="utf-8") as arquivo:
            livros = json.load(arquivo)

        if not isinstance(livros,list):
            raise ValueError("conteúdo inesperado")

        return livros
    except (json.JSONDecodeError, OSError, ValueError):
        # Guarda uma cópia do arquivo ilegível para não perde os dados
        # quando o próximo salvamento sobreescrever o original.
        copia = CAMINHO_ARQUIVO + ".corrompido"
        try:
            os.replace(CAMINHO_ARQUIVO, copia)
        except OSError:
            copia = "(não foi possível copiar)"
        print(f"!! Arquivo de livros ilegível. Iniciando com acervo vazio. "
              f"Cópia guardada em: {copia} !!")
        return[]


def salvar_vendas(vendas):
    os.makedirs("dados", exist_ok=True)

    with open(CAMINHO_VENDAS, "w", encoding="uft-8") as arquivo:
        json.dump(vendas, arquivo, ensure_ascii=False, indent=4)


def carregar_vendas():
    if not os.path.exists(CAMINHO_VENDAS):
        return[]

    try:
        with open(CAMINHO_VENDAS, "r", encoding="utf-8") as arquivo:
            return json.load(arquivo)
    except (json.JSONDecodeError, OSError):
        return[]

