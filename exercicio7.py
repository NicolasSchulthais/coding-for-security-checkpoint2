def calcular(n1, n2, operacao):
    if operacao == "+":
        return n1 + n2
    elif operacao == "-":
        return n1 - n2
    elif operacao == "*":
        return n1 * n2
    elif operacao == "/":
        return n1 / n2
    else:
        raise ValueError(f"Operação '{operacao}' não suportada. Use +, -, * ou /")


while True:
    try:
        entrada = input("\nNúmero 1: ")
        if entrada.lower() == "sair":
            print("Encerrando calculadora.")
            break

        n1 = float(entrada)
        n2 = float(input("Número 2: "))
        operacao = input("Operação: ")

        resultado = calcular(n1, n2, operacao)

    except ValueError as e:
        if "não suportada" in str(e):
            print(f"Erro: {e}")
        else:
            print("Erro: Digite apenas números!")
    except ZeroDivisionError:
        print("Erro: Divisão por zero!")
    else:
        print(f"Resultado: {resultado:.2f}")
    finally:
        print("Operação processada.")
    