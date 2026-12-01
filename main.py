from arvore_decisao import criar_arvore, percorrer_arvore, validar_arvore


def perguntar(codigo, texto):
    while True:
        resposta = input(f"{codigo} - {texto} [s/n]: ").strip().lower()
        if resposta in {"s", "sim"}:
            return True
        if resposta in {"n", "nao", "não"}:
            return False
        print("Resposta inválida. Digite s ou n.")


def main():
    arvore = criar_arvore()
    erros = validar_arvore(arvore)
    if erros:
        print("Erro na estrutura da árvore:", "; ".join(erros))
        return

    print("=== ÁRVORE DE DECISÃO PARA TRIAGEM ===")
    print("Protótipo acadêmico.\n")
    resultado, historico = percorrer_arvore(arvore, perguntar)

    print("\n=== CAMINHO PERCORRIDO ===")
    for codigo, _, resposta in historico:
        print(f"{codigo}: {'SIM' if resposta else 'NÃO'}")

    r = resultado.resultado
    print("\n=== RESULTADO ===")
    print(f"Nível: {r['nivel']} - {r['cor']}")
    print(f"Prioridade: {r['prioridade']}")
    print(f"Tempo-alvo: {r['tempo']}")
    print(f"Critério final: {r['criterio']}")
    print(f"Perguntas respondidas: {len(historico)}")


if __name__ == "__main__":
    main()
