# Árvore de decisão para triagem - protótipo acadêmico

Projeto didático desenvolvido em Python para representar uma árvore binária de classificação de prioridade em cinco níveis.

## Arquivos

- `arvore_decisao.py`: estrutura dos nós, montagem da árvore, percurso, validação e estatísticas.
- `main.py`: execução interativa pelo terminal.
- `casos_teste.py`: 15 casos sintéticos usados na validação funcional.
- `teste_arvore.py`: executa os testes e resume os resultados.

## Como executar

```bash
python main.py
```

Para executar os testes:

```bash
python teste_arvore.py
```

## Base das perguntas

As perguntas de alta prioridade foram construídas a partir de situações explicitamente citadas no artigo TriIAge: suspeita de AVC, hemorragia na gestação, corte profundo com sangramento não controlado, convulsão prolongada, ideação suicida com plano e meio disponível e queimadura de segundo grau com dor intensa.

O artigo informa o nível de referência de AVC e hemorragia na gestação (nível 1) e do corte profundo com sangramento não controlado (nível 2). Para convulsão prolongada, ideação suicida e queimadura, o texto informa apenas que eram casos graves entre os níveis 1 e 2, sem identificar individualmente o nível de cada um. Por isso, o protótipo inclui uma confirmação profissional antes de escolher entre os níveis 1 e 2.

Os ramos 3, 4 e 5 são demonstrativos e existem para completar a estrutura acadêmica de cinco níveis. O projeto não constitui protocolo clínico validado e não deve ser utilizado em atendimento real.

## Resultado atual dos testes

Execução de referência no ambiente de validação:

```text
Casos executados: 15
Testes aprovados: 15/15
Distribuição por nível: N1=3, N2=3, N3=3, N4=3, N5=3
Média de perguntas: 4.8
Máximo de perguntas: 6
Estrutura: 7 decisões, 8 folhas, 15 nós
Maior caminho da árvore: 6 perguntas
```

O código usa somente recursos básicos da linguagem e é compatível com Python 3.14.
