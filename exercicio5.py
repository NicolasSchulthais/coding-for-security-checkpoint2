def contador_palavras(texto):
    contagem = {}

    for palavra in texto.lower().split():
        if palavra in contagem:
            contagem[palavra] += 1
        else:
            contagem[palavra] = 1

    ordenado = sorted(contagem.items(), key=lambda x: x[1], reverse=True)

    print("=== Contagem de Palavras ===")
    for palavra, qtd in ordenado:
        vezes = "vez" if qtd == 1 else "vezes"
        print(f'"{palavra}"{"":5} → {qtd} {vezes}')

    mais_frequente = ordenado[0]
    print(f'\nPalavra mais frequente: "{mais_frequente[0]}" ({mais_frequente[1]} vezes)')
    print(f"Total de palavras únicas: {len(contagem)}")


texto = input("Digite um texto: ")
contador_palavras(texto)