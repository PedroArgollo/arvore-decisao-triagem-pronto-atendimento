def caso(nome, nivel, **respostas):
    return {"nome": nome, "nivel": nivel, "respostas": respostas}


SEM_ALTA = {"P1": False, "P2": False, "P3": False, "P4": False}

CASOS = [
    caso("Suspeita de AVC", 1, P1=True),
    caso("Hemorragia na gestação", 1, P1=False, P2=True),
    caso("Caso grave com risco imediato confirmado", 1,
         P1=False, P2=False, P3=False, P4=True, P5=True),

    caso("Corte profundo com sangramento não controlado", 2,
         P1=False, P2=False, P3=True),
    caso("Caso grave sem risco imediato confirmado A", 2,
         P1=False, P2=False, P3=False, P4=True, P5=False),
    caso("Caso grave sem risco imediato confirmado B", 2,
         P1=False, P2=False, P3=False, P4=True, P5=False),

    caso("Condição urgente A", 3, **SEM_ALTA, P6=True),
    caso("Condição urgente B", 3, **SEM_ALTA, P6=True),
    caso("Condição urgente C", 3, **SEM_ALTA, P6=True),

    caso("Condição pouco urgente A", 4, **SEM_ALTA, P6=False, P7=True),
    caso("Condição pouco urgente B", 4, **SEM_ALTA, P6=False, P7=True),
    caso("Condição pouco urgente C", 4, **SEM_ALTA, P6=False, P7=True),

    caso("Condição não urgente A", 5, **SEM_ALTA, P6=False, P7=False),
    caso("Condição não urgente B", 5, **SEM_ALTA, P6=False, P7=False),
    caso("Condição não urgente C", 5, **SEM_ALTA, P6=False, P7=False),
]
