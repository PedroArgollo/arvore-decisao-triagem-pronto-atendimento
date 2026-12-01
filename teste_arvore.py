from collections import Counter
from statistics import mean

from arvore_decisao import criar_arvore, estatisticas_arvore, percorrer_arvore, validar_arvore
from casos_teste import CASOS


def executar(caso):
    def responder(codigo, _):
        assert codigo in caso["respostas"], f"Falta resposta para {codigo} em {caso['nome']}"
        return caso["respostas"][codigo]
    return percorrer_arvore(criar_arvore(), responder)


def main():
    arvore = criar_arvore()
    assert not validar_arvore(arvore)

    acertos, perguntas, niveis = 0, [], Counter()
    for caso in CASOS:
        resultado, historico = executar(caso)
        assert resultado.resultado["nivel"] == caso["nivel"]
        acertos += 1
        perguntas.append(len(historico))
        niveis[caso["nivel"]] += 1

    total, folhas, decisoes, max_caminho = estatisticas_arvore(arvore)
    print(f"Casos executados: {len(CASOS)}")
    print(f"Testes aprovados: {acertos}/{len(CASOS)}")
    print("Distribuição por nível:", ", ".join(f"N{n}={niveis[n]}" for n in range(1, 6)))
    print(f"Média de perguntas: {mean(perguntas):.1f}")
    print(f"Máximo de perguntas: {max(perguntas)}")
    print(f"Estrutura: {decisoes} decisões, {folhas} folhas, {total} nós")
    print(f"Maior caminho da árvore: {max_caminho} perguntas")


if __name__ == "__main__":
    main()
