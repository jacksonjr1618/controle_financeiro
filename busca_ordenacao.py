"""Algoritmos: ordenação por inserção, busca sequencial e busca binária."""

def fora_de_ordem(a, b, decrescente):
    if decrescente:
        return a < b
    return a > b


def ordenar_insercao(registros, chave, decrescente=False):
    lista = registros[:]
    for i in range(1, len(lista)):
        atual = lista[i]
        j = i - 1
        while j >= 0 and fora_de_ordem(chave(lista[j]), chave(atual), decrescente):
            lista[j + 1] = lista[j]
            j -= 1
        lista[j + 1] = atual
    return lista


def busca_sequencial(lista, valor):
    comparacoes = 0
    for i in range(len(lista)):
        comparacoes += 1
        if lista[i] == valor:
            return i, comparacoes
    return -1, comparacoes


def busca_binaria(ordenada, chave, alvo):
    inicio = 0
    fim = len(ordenada) - 1
    achado = -1
    comparacoes = 0
    while inicio <= fim:
        meio = (inicio + fim) // 2
        comparacoes += 1
        if chave(ordenada[meio]) == alvo:
            achado = meio
            fim = meio - 1  # pode haver outro igual mais à esquerda
        elif chave(ordenada[meio]) < alvo:
            inicio = meio + 1
        else:
            fim = meio - 1
    return achado, comparacoes
