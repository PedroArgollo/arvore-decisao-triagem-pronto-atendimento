class No:
    """Nó de decisão ou folha de resultado."""

    def __init__(self, codigo, pergunta=None, resultado=None):
        self.codigo = codigo
        self.pergunta = pergunta
        self.resultado = resultado
        self.sim = None
        self.nao = None

    @property
    def folha(self):
        return self.resultado is not None


def folha(codigo, nivel, cor, prioridade, tempo, criterio):
    return No(codigo, resultado={
        "nivel": nivel,
        "cor": cor,
        "prioridade": prioridade,
        "tempo": tempo,
        "criterio": criterio,
    })


def decisao(codigo, pergunta, sim, nao):
    no = No(codigo, pergunta=pergunta)
    no.sim, no.nao = sim, nao
    return no


def criar_arvore():
    # Resultados finais.
    n1_avc = folha("R1_AVC", 1, "Vermelho", "Emergência", "Imediato",
                   "Suspeita de acidente vascular cerebral (AVC).")
    n1_gest = folha("R1_GEST", 1, "Vermelho", "Emergência", "Imediato",
                    "Hemorragia na gestação.")
    n1_rev = folha("R1_REV", 1, "Vermelho", "Emergência", "Imediato",
                   "Caso grave com risco imediato à vida confirmado.")
    n2_corte = folha("R2_CORTE", 2, "Laranja", "Muito urgente", "10 minutos",
                     "Corte profundo com sangramento não controlado.")
    n2_rev = folha("R2_REV", 2, "Laranja", "Muito urgente", "10 minutos",
                   "Caso grave sem confirmação de risco imediato à vida.")
    n3 = folha("R3", 3, "Amarelo", "Urgente", "60 minutos",
               "Condição urgente sem critério de alta prioridade identificado.")
    n4 = folha("R4", 4, "Verde", "Pouco urgente", "120 minutos",
               "Condição pouco urgente.")
    n5 = folha("R5", 5, "Azul", "Não urgente", "240 minutos",
               "Condição não urgente no fluxo demonstrativo.")

    # A fonte descreve P4 como casos graves entre os níveis 1 e 2, mas não
    # informa o nível individual de cada situação. P5 mantém essa incerteza
    # explícita e exige confirmação profissional antes da escolha final.
    p5 = decisao("P5", "Na avaliação profissional, há risco imediato à vida?",
                 n1_rev, n2_rev)
    p7 = decisao("P7", "Na ausência dos critérios anteriores, o quadro é pouco urgente?",
                 n4, n5)
    p6 = decisao("P6", "Na ausência dos critérios anteriores, o quadro é urgente?",
                 n3, p7)
    p4 = decisao(
        "P4",
        "Há convulsão prolongada, ideação suicida com plano e meio disponível "
        "ou queimadura de segundo grau com dor intensa?",
        p5, p6,
    )
    p3 = decisao("P3", "Há corte profundo com sangramento não controlado?",
                 n2_corte, p4)
    p2 = decisao("P2", "Há hemorragia durante a gestação?", n1_gest, p3)
    return decisao("P1", "Há sinais de suspeita de acidente vascular cerebral (AVC)?",
                   n1_avc, p2)


def percorrer_arvore(no, responder, historico=None):
    """Percorre a árvore recursivamente até chegar a uma folha."""
    historico = [] if historico is None else historico
    if no.folha:
        return no, historico

    resposta = responder(no.codigo, no.pergunta)
    historico.append((no.codigo, no.pergunta, resposta))
    return percorrer_arvore(no.sim if resposta else no.nao, responder, historico)


def validar_arvore(raiz):
    """Retorna uma lista de erros estruturais encontrados."""
    erros, visitados = [], set()

    def visitar(no):
        if id(no) in visitados:
            return
        visitados.add(id(no))
        if no.folha:
            if not all(no.resultado.values()):
                erros.append(f"Folha incompleta: {no.codigo}")
            return
        if not no.pergunta or no.sim is None or no.nao is None:
            erros.append(f"Nó incompleto: {no.codigo}")
            return
        visitar(no.sim)
        visitar(no.nao)

    visitar(raiz)
    return erros


def estatisticas_arvore(raiz):
    """Calcula quantidade de nós, folhas, decisões e maior caminho."""
    visitados = set()

    def contar(no, perguntas):
        if id(no) in visitados:
            return 0, 0, 0, perguntas
        visitados.add(id(no))
        if no.folha:
            return 1, 1, 0, perguntas
        a = contar(no.sim, perguntas + 1)
        b = contar(no.nao, perguntas + 1)
        return 1 + a[0] + b[0], a[1] + b[1], 1 + a[2] + b[2], max(a[3], b[3])

    total, folhas, decisoes, max_perguntas = contar(raiz, 0)
    return total, folhas, decisoes, max_perguntas
