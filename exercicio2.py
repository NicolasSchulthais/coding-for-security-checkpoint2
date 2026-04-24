def valida_senha(senha):
    especiais = "!@#$%&*"
    problemas = []

    if len(senha) < 8:
        problemas.append("Minimo de 8 caracteres não atingido")
    if not any(c.isupper() for c in senha):
        problemas.append("Falta pelo menos 1 letra maiuscula")
    if not any(c.islower() for c in senha):
        problemas.append("Falta pelo menos 1 letra minuscula")
    if not any(c.isdigit() for c in senha):
        problemas.append("Falta pelo menos 1 numero")
    if not any(c in especiais for c in senha):
        problemas.append("Falta pelo menos 1 caractere especial (!@#$%&*)")

    return problemas


while True:
    senha = input("Digite uma senha: ")
    problemas = valida_senha(senha)

    if not problemas:
        print("Senha válida!")
        break

    print("Senha inválida! Problemas encontrados:")
    for problema in problemas:
        print(problema)
    print("Digite outra senha:")