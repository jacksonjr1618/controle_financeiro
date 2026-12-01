# Controle Financeiro Pessoal (Python)

Projeto Integrado: Laboratório de Programação.

Programa de terminal para organizar as finanças: registra rendas e despesas
por categoria, calcula o saldo, gera relatórios por período, alerta sobre gastos
excessivos, acompanha uma meta de economia e salva tudo em arquivo.

## Como rodar

Precisa só do Python 3.8 ou superior (nenhuma biblioteca extra).
Os arquivos `main.py` e `busca_ordenacao.py` precisam ficar **na mesma pasta**.

```
python main.py
```

(em alguns sistemas o comando é `python3 main.py`; no IDLE, abra o `main.py` e aperte F5)

Na primeira execução o programa pergunta a renda mensal. As datas são digitadas
como `dd/mm/aaaa` (ou `ddmmaaaa`) e os menus de escolha usam números.

Para testar com dados prontos: copie `lancamentos_exemplo.csv` para
`lancamentos.csv` (na mesma pasta) antes de rodar.

## Arquivos

- `main.py`: menu, telas e regras do programa
- `busca_ordenacao.py`: ordenação por inserção, busca sequencial e busca binária
- `lancamentos_exemplo.csv`: dados de exemplo para teste
- `lancamentos.csv` e `config.json`: criados automaticamente (lançamentos, limites e meta)

## Quadro de requisitos

| Pergunta | Resposta |
|---|---|
| Problema | Famílias sem educação financeira têm dificuldade de saber para onde o dinheiro vai |
| Entradas | Data (dd/mm/aaaa), tipo, categoria e valor de cada lançamento; limites e meta |
| Saídas | Lista ordenada, busca, relatório por período, despesas por categoria e mês, alertas, progresso da meta |
| Requisitos funcionais | Cadastrar, listar, buscar por mês ou valor, ordenar, gerar relatório, alertar, acompanhar meta, desfazer, salvar e carregar |
| Regras | Valor maior que zero; data válida; tipo e categoria de listas fixas |
| Armazenamento | Lista de dicionários na memória; CSV e JSON no disco |

## Onde cada conteúdo da disciplina aparece

| Conteúdo | Onde |
|---|---|
| Laços, decisões, contadores e acumuladores | `resumo_por_categoria`, `estatisticas_despesas` |
| Registros e lista de registros | lista de dicionários `lancamentos`, `criar_lancamento` |
| Pesquisa sequencial e binária | `busca_sequencial` e `busca_binaria` (`busca_ordenacao.py`) |
| Ordenação à mão (sem `sorted()`) | `ordenar_insercao` (`busca_ordenacao.py`) |
| Matriz | `matriz_categoria_mes` |
| Recursão | `soma_recursiva` |
| CSV e JSON | `salvar_csv`, `carregar_csv`, `salvar_config`, `carregar_config` |
| Média, maior e menor | `estatisticas_despesas` |
| Strings | `strip()`, `replace()`, `split()`, `zfill()`, `normalizar_data`, `formatar_moeda` |
| Funções com parâmetros e retorno | o programa inteiro |
| Pilha com função real | lista `historico` com `append()` e `pop()` em `tela_desfazer` (desfazer último lançamento) |
| Validação de entradas | `ler_valor`, `ler_data`, `ler_mes`, `ler_escolha` |
