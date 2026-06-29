import json
import os

ARQUIVO_DADOS = "presentes.json"
STATUS_VALIDOS = ["sugestão", "próximo a comprar", "comprado"]


def carregar_dados():
    if not os.path.exists(ARQUIVO_DADOS):
        return []
    try:
        with open(ARQUIVO_DADOS, "r", encoding="utf-8") as arquivo:
            dados = json.load(arquivo)
        return dados
    except json.JSONDecodeError:
        print("Arquivo corrompido. Começando do zero.")
        return []


def salvar_dados(pessoas):
    with open(ARQUIVO_DADOS, "w", encoding="utf-8") as arquivo:
        json.dump(pessoas, arquivo, indent=4, ensure_ascii=False)


def adicionar_pessoa(pessoas, nome, parentesco, aniversario):
    nova_pessoa = {
        "nome": nome.strip(),
        "parentesco": parentesco.strip(),
        "aniversario": aniversario.strip(),
        "presentes": []
    }
    pessoas.append(nova_pessoa)
    salvar_dados(pessoas)
    return nova_pessoa


def editar_pessoa(pessoas, indice, nome, parentesco, aniversario):
    pessoas[indice]["nome"] = nome.strip()
    pessoas[indice]["parentesco"] = parentesco.strip()
    pessoas[indice]["aniversario"] = aniversario.strip()
    salvar_dados(pessoas)


def excluir_pessoa(pessoas, indice):
    pessoas.pop(indice)
    salvar_dados(pessoas)


def buscar_pessoas_por_nome(pessoas, termo_busca):
    termo_busca = termo_busca.lower().strip()
    resultado = []
    for pessoa in pessoas:
        if termo_busca in pessoa["nome"].lower():
            resultado.append(pessoa)
    return resultado


def adicionar_presente(pessoas, indice_pessoa, item, status="sugestão"):
    if status not in STATUS_VALIDOS:
        status = "sugestão"
    novo_presente = {
        "item": item.strip(),
        "status": status
    }
    pessoas[indice_pessoa]["presentes"].append(novo_presente)
    salvar_dados(pessoas)
    return novo_presente


def editar_status_presente(pessoas, indice_pessoa, indice_presente, novo_status):
    if novo_status in STATUS_VALIDOS:
        pessoas[indice_pessoa]["presentes"][indice_presente]["status"] = novo_status
        salvar_dados(pessoas)
        return True
    return False


def excluir_presente(pessoas, indice_pessoa, indice_presente):
    pessoas[indice_pessoa]["presentes"].pop(indice_presente)
    salvar_dados(pessoas)


def contar_presentes_por_status(pessoa):
    contagem = {}
    for status in STATUS_VALIDOS:
        contagem[status] = 0
    for presente in pessoa["presentes"]:
        contagem[presente["status"]] += 1
    return contagem