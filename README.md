# Árvore de Decisão para Triagem em Pronto Atendimento

Protótipo acadêmico desenvolvido em **Python** para representar, por meio de uma **árvore de decisão binária**, um fluxo simplificado de classificação de prioridade em pronto atendimento.

O projeto foi desenvolvido como aplicação prática de **Estruturas de Dados**, utilizando nós de decisão, ramos `SIM/NÃO` e folhas de resultado. A árvore recebe respostas sucessivas pelo terminal e percorre somente o caminho correspondente até alcançar um dos cinco níveis de prioridade definidos no protótipo.

> **Aviso:** este projeto possui finalidade exclusivamente acadêmica. Não constitui protocolo clínico validado e não deve ser utilizado para tomada de decisão em atendimentos reais.

---

## Integrantes

- **Pedro Antonio Argollo da Silva**
- **Ronaldo Barbosa dos Santos Neto**
- **Tiago Ferrari Lobato Gomes**
- **Vinícius Santos Lisbôa**

**Orientador:** Sérgio Roberto Santos Santana  
**Curso:** Sistemas de Informação  
**Instituição:** Universidade Tiradentes (UNIT) — Aracaju/SE

---

## Sobre o projeto

O projeto apresenta uma implementação de árvore de decisão aplicada a um cenário de triagem em pronto atendimento.

A proposta é demonstrar como uma estrutura de dados em árvore pode organizar uma sequência de decisões. Cada nó contém uma pergunta com duas possibilidades de resposta:

- `SIM`: segue para um determinado ramo;
- `NÃO`: segue para outro ramo.

O percurso continua até atingir uma folha da árvore, que representa o resultado final da classificação.

A implementação permite observar:

- como os nós são conectados;
- como uma resposta determina o próximo ramo;
- como diferentes sequências de respostas levam a resultados diferentes;
- quantas perguntas são realizadas em cada caminho;
- quais nós foram visitados durante a execução;
- como validar automaticamente a estrutura da árvore;
- como executar testes funcionais sobre caminhos previamente definidos.

---

## Objetivo

O objetivo do protótipo é representar computacionalmente uma sequência de decisões de triagem utilizando uma árvore binária.

O projeto procura demonstrar, principalmente, conceitos relacionados a:

- árvores de decisão;
- nós;
- folhas;
- ramificações;
- percurso recursivo;
- validação estrutural;
- complexidade do percurso;
- testes automatizados;
- organização de regras em uma estrutura de dados.

O foco é a **implementação computacional da árvore**, e não a criação de um sistema clínico pronto para uso real.

---

## Tecnologias utilizadas

| Tecnologia | Utilização |
|---|---|
| Python 3.14.3 | Implementação da árvore e execução do projeto |
| Biblioteca padrão do Python | Validação, contagem e cálculo das estatísticas dos testes |
| Terminal | Entrada das respostas e exibição dos resultados |
| `collections.Counter` | Contagem dos resultados por nível |
| `statistics.mean` | Cálculo da média de perguntas dos testes |

O projeto **não utiliza bibliotecas externas**. Portanto, não é necessário executar `pip install` ou instalar pacotes adicionais.

---

## Estrutura do projeto

```text
arvore-decisao-triagem-pronto-atendimento/
│
├── arvore_decisao.py
├── main.py
├── casos_teste.py
├── teste_arvore.py
└── README.md
```

### `arvore_decisao.py`

É o arquivo principal da estrutura da árvore.

Nele estão:

- a classe `No`;
- a função `folha()`;
- a função `decisao()`;
- a função `criar_arvore()`;
- a função `percorrer_arvore()`;
- a função `validar_arvore()`;
- a função `estatisticas_arvore()`.

A função `criar_arvore()` monta e conecta os nós do protótipo.

A função `percorrer_arvore()` percorre a estrutura de forma recursiva, seguindo apenas o ramo correspondente à resposta recebida.

### `main.py`

Responsável pela execução interativa do projeto.

O arquivo:

1. cria a árvore;
2. verifica se sua estrutura possui erros;
3. apresenta as perguntas no terminal;
4. recebe respostas `s/n`;
5. percorre a árvore;
6. exibe o caminho realizado;
7. apresenta o resultado final.

### `casos_teste.py`

Contém os **15 casos sintéticos** utilizados para verificar o comportamento da implementação.

Foram definidos:

- 3 casos para o nível 1;
- 3 casos para o nível 2;
- 3 casos para o nível 3;
- 3 casos para o nível 4;
- 3 casos para o nível 5.

Cada caso possui uma sequência de respostas previamente definida e um nível esperado.

### `teste_arvore.py`

Executa automaticamente os casos presentes em `casos_teste.py`.

Além de verificar se cada caso alcança o nível esperado, o arquivo calcula:

- quantidade de casos executados;
- quantidade de testes aprovados;
- distribuição dos casos por nível;
- média de perguntas;
- máximo de perguntas;
- quantidade de decisões;
- quantidade de folhas;
- quantidade total de nós;
- maior caminho da árvore.

---

## Estrutura da árvore

A árvore atual possui **7 nós de decisão** e **8 folhas de resultado**.

O fluxo principal é:

```text
P1 - Há sinais de suspeita de AVC?
│
├── SIM → Nível 1
│
└── NÃO → P2
           │
           ├── SIM → Nível 1
           │
           └── NÃO → P3
                      │
                      ├── SIM → Nível 2
                      │
                      └── NÃO → P4
                                 │
                                 ├── SIM → P5
                                 │          │
                                 │          ├── SIM → Nível 1
                                 │          └── NÃO → Nível 2
                                 │
                                 └── NÃO → P6
                                            │
                                            ├── SIM → Nível 3
                                            │
                                            └── NÃO → P7
                                                       │
                                                       ├── SIM → Nível 4
                                                       └── NÃO → Nível 5
```

### Nós de decisão

| Nó | Pergunta / função |
|---|---|
| P1 | Suspeita de acidente vascular cerebral (AVC) |
| P2 | Hemorragia durante a gestação |
| P3 | Corte profundo com sangramento não controlado |
| P4 | Convulsão prolongada, ideação suicida com plano/meio ou queimadura de segundo grau com dor intensa |
| P5 | Confirmação profissional de risco imediato à vida |
| P6 | Verificação demonstrativa de quadro urgente |
| P7 | Verificação demonstrativa de quadro pouco urgente |

---

## Resultados possíveis

Cada folha da árvore contém informações sobre:

- nível;
- cor;
- prioridade;
- tempo-alvo;
- critério que levou ao resultado.

No protótipo atual:

| Nível | Cor | Prioridade | Tempo-alvo |
|---|---|---|---|
| 1 | Vermelho | Emergência | Imediato |
| 2 | Laranja | Muito urgente | 10 minutos |
| 3 | Amarelo | Urgente | 60 minutos |
| 4 | Verde | Pouco urgente | 120 minutos |
| 5 | Azul | Não urgente | 240 minutos |

Os níveis 3, 4 e 5 possuem ramos **demonstrativos** no projeto e não devem ser interpretados como regras clínicas validadas.

---

## Base utilizada para as perguntas

As situações de maior prioridade foram organizadas a partir de casos discutidos no trabalho **TriIAge**, utilizado como uma das referências do artigo relacionado ao projeto.

Entre as situações representadas na árvore estão:

- suspeita de AVC;
- hemorragia na gestação;
- corte profundo com sangramento não controlado;
- convulsão prolongada;
- ideação suicida com plano e meio disponível;
- queimadura de segundo grau com dor intensa.

No material analisado, AVC e hemorragia na gestação aparecem como situações de referência de nível 1, enquanto o corte profundo com sangramento não controlado aparece como nível 2.

As situações reunidas em P4 aparecem como casos graves entre os níveis 1 e 2, sem definição individual do nível de cada uma. Por esse motivo, o protótipo utiliza P5 como uma etapa adicional de confirmação profissional antes de escolher entre os níveis 1 e 2.

---

# Como executar o projeto

## 1. Pré-requisito

É necessário possuir o **Python** instalado no computador.

A versão utilizada no desenvolvimento e nos testes foi:

```text
Python 3.14.3
```

Para verificar a versão instalada, abra o terminal e execute:

```bash
python --version
```

No Windows, também pode ser usado:

```bash
py --version
```

---

## 2. Baixar o projeto

### Opção A — Clonar pelo Git

Execute:

```bash
git clone https://github.com/PedroArgollo/arvore-decisao-triagem-pronto-atendimento.git
```

Depois entre na pasta:

```bash
cd arvore-decisao-triagem-pronto-atendimento
```

### Opção B — Baixar pelo GitHub

Também é possível:

1. acessar o repositório;
2. clicar em **Code**;
3. escolher **Download ZIP**;
4. extrair o arquivo;
5. abrir o terminal dentro da pasta extraída.

---

## 3. Conferir os arquivos

Dentro da pasta devem existir:

```text
arvore_decisao.py
main.py
casos_teste.py
teste_arvore.py
README.md
```

---

## 4. Executar o programa

No terminal, dentro da pasta do projeto, execute:

```bash
python main.py
```

No Windows, caso o comando `python` não funcione, utilize:

```bash
py main.py
```

O programa exibirá:

```text
=== ÁRVORE DE DECISÃO PARA TRIAGEM ===
Protótipo acadêmico. Não utilizar para decisão clínica real.
```

Em seguida, serão apresentadas perguntas no formato:

```text
P1 - Há sinais de suspeita de acidente vascular cerebral (AVC)? [s/n]:
```

Responda:

```text
s
```

para **SIM**, ou:

```text
n
```

para **NÃO**.

Também são aceitos:

```text
sim
nao
não
```

Caso seja digitada uma resposta diferente, o programa solicitará uma nova entrada.

---

## 5. Entender o resultado

Ao chegar a uma folha da árvore, o programa mostra primeiro o caminho percorrido.

Exemplo:

```text
=== CAMINHO PERCORRIDO ===
P1: NÃO
P2: NÃO
P3: SIM
```

Depois apresenta o resultado:

```text
=== RESULTADO ===
Nível: 2 - Laranja
Prioridade: Muito urgente
Tempo-alvo: 10 minutos
Critério final: Corte profundo com sangramento não controlado.
Perguntas respondidas: 3
```

O número de perguntas depende do caminho realizado.

O menor caminho atual utiliza **1 pergunta** e o maior utiliza **6 perguntas**.

---

# Como executar os testes

Para executar os 15 casos sintéticos, utilize:

```bash
python teste_arvore.py
```

No Windows, se necessário:

```bash
py teste_arvore.py
```

A execução de referência produz:

```text
Casos executados: 15
Testes aprovados: 15/15
Distribuição por nível: N1=3, N2=3, N3=3, N4=3, N5=3
Média de perguntas: 4.8
Máximo de perguntas: 6
Estrutura: 7 decisões, 8 folhas, 15 nós
Maior caminho da árvore: 6 perguntas
```

Os **15/15 testes aprovados** indicam que os casos programados chegaram às folhas esperadas.

Esse resultado representa uma **validação funcional do código**. Ele não significa 100% de acurácia clínica.

---

# Como modificar a árvore

A maior parte das alterações na estrutura deve ser realizada em:

```text
arvore_decisao.py
```

## Criar uma nova folha

Uma folha pode ser criada com a função:

```python
folha(codigo, nivel, cor, prioridade, tempo, criterio)
```

Exemplo:

```python
novo_resultado = folha(
    "R_EXEMPLO",
    3,
    "Amarelo",
    "Urgente",
    "60 minutos",
    "Critério de exemplo."
)
```

## Criar um novo nó de decisão

Use:

```python
decisao(codigo, pergunta, sim, nao)
```

Exemplo:

```python
novo_no = decisao(
    "P8",
    "Pergunta de exemplo?",
    resultado_sim,
    resultado_nao
)
```

O terceiro parâmetro representa o destino quando a resposta for `SIM`, e o quarto representa o destino quando for `NÃO`.

---

## Adicionar ou alterar casos de teste

Os testes ficam em:

```text
casos_teste.py
```

Um caso é criado informando:

- nome do caso;
- nível esperado;
- respostas para os nós visitados.

Exemplo:

```python
caso(
    "Exemplo",
    3,
    P1=False,
    P2=False,
    P3=False,
    P4=False,
    P6=True
)
```

Depois de qualquer alteração na árvore ou nos casos, execute novamente:

```bash
python teste_arvore.py
```

Isso permite verificar se os caminhos continuam funcionando como esperado.

---

# Validação da estrutura

Antes da execução interativa, `main.py` chama:

```python
validar_arvore(arvore)
```

A função verifica se existem problemas como:

- nó de decisão sem pergunta;
- nó sem ramo `SIM`;
- nó sem ramo `NÃO`;
- folha com informações incompletas.

Caso seja encontrado algum problema, a execução é interrompida e o erro é informado no terminal.

---

# Percurso recursivo

O percurso da árvore é realizado pela função:

```python
percorrer_arvore()
```

Enquanto o nó atual não for uma folha, a função:

1. apresenta a pergunta;
2. recebe a resposta;
3. registra a decisão no histórico;
4. escolhe o ramo `sim` ou `nao`;
5. chama novamente a função para o próximo nó.

Quando uma folha é alcançada, o resultado e o histórico do percurso são retornados.

Por esse motivo, o custo do percurso depende da altura da árvore, podendo ser representado por:

```text
O(h)
```

Na estrutura atual:

```text
h = 6
```

porque o maior caminho possui seis decisões.

---

# Estatísticas atuais

| Métrica | Resultado |
|---|---|
| Casos sintéticos | 15 |
| Testes aprovados | 15/15 |
| Casos por nível | 3 |
| Média de perguntas | 4.8 |
| Máximo de perguntas | 6 |
| Menor percurso | 1 pergunta |
| Nós de decisão | 7 |
| Folhas | 8 |
| Total de nós | 15 |
| Maior caminho | 6 perguntas |
| Complexidade do percurso | O(h) |

---

# Limitações do projeto

Este projeto foi criado para fins acadêmicos e possui limitações importantes.

Os 15 casos utilizados são sintéticos e foram preparados para verificar o funcionamento dos caminhos implementados. Portanto, os testes medem a **consistência funcional do software**, e não sua eficácia em pacientes reais.

Além disso:

- os níveis 3, 4 e 5 utilizam critérios demonstrativos;
- P5 exige uma avaliação profissional;
- a árvore não substitui protocolos oficiais;
- não houve validação clínica com pacientes reais;
- não foram calculadas métricas clínicas como sensibilidade, especificidade, subtriagem ou sobretriagem.

Qualquer evolução para uso clínico exigiria uma base validada, protocolo autorizado e avaliação de profissionais habilitados.

---

# Possíveis evoluções

Como continuidade acadêmica, o projeto pode receber:

- substituição dos ramos demonstrativos por discriminadores de protocolo validado;
- novos casos de teste independentes;
- comparação com classificações realizadas por profissionais;
- armazenamento das triagens em banco de dados;
- interface gráfica;
- API para comunicação com outros sistemas;
- geração de relatórios;
- novas métricas de avaliação.

Essas evoluções não fazem parte da versão atual do código.

---

# Repositório

Código-fonte disponível em:

**https://github.com/PedroArgollo/arvore-decisao-triagem-pronto-atendimento**

---

## Observação final

Este repositório acompanha um trabalho acadêmico sobre o uso de árvores de decisão na triagem em pronto atendimento.

A implementação demonstra a aplicação de conceitos de **Estruturas de Dados** em um problema de classificação sequencial, permitindo acompanhar o caminho percorrido pela árvore, validar sua estrutura e testar automaticamente diferentes sequências de respostas.

**Uso exclusivamente acadêmico e demonstrativo.**
