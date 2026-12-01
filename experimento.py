"""
Experimento: qual busca é mais rápida?
Compara a busca sequencial e a busca binária (de busca_ordenacao.py)
com 100, 1.000 e 10.000 registros, medindo comparações e tempo.

Para rodar:  python experimento.py
"""

import random
import time

from busca_ordenacao import busca_sequencial, busca_binaria

random.seed(42)  # sorteio fixo: quem rodar de novo obtém as mesmas comparações

BUSCAS = 100

print("Registros | Comparações (seq.) | Comparações (bin.) | Tempo seq. (ms) | Tempo bin. (ms)")
for n in [100, 1000, 10000]:
    # n registros com código de 1 a n, já em ordem (para a busca binária)
    ordenados = []
    for codigo in range(1, n + 1):
        ordenados.append({"codigo": codigo})

    # a mesma lista de códigos, embaralhada (para a busca sequencial)
    embaralhados = []
    for codigo in range(1, n + 1):
        embaralhados.append(codigo)
    random.shuffle(embaralhados)

    alvos = []
    for _ in range(BUSCAS):
        alvos.append(random.randint(1, n))

    total_seq = 0
    inicio = time.perf_counter()
    for alvo in alvos:
        _, comp = busca_sequencial(embaralhados, alvo)
        total_seq += comp
    tempo_seq = (time.perf_counter() - inicio) * 1000

    total_bin = 0
    inicio = time.perf_counter()
    for alvo in alvos:
        _, comp = busca_binaria(ordenados, lambda r: r["codigo"], alvo)
        total_bin += comp
    tempo_bin = (time.perf_counter() - inicio) * 1000

    print(f"{n} | {total_seq / BUSCAS:.1f} | {total_bin / BUSCAS:.1f} | "
          f"{tempo_seq:.2f} | {tempo_bin:.2f}")
