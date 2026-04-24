import random

caracteres = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789!@#$%&*"
especiais = "!@#$%&*"


def avaliar_forca(senha):
    if len(senha) < 8:
        return "Fraca"
    tem_upper  = any(c.isupper() for c in senha)
    tem_lower  = any(c.islower() for c in senha)
    tem_numero = any(c.isdigit() for c in senha)
    tem_especial = any(c in especiais for c in senha)
    if tem_upper and tem_lower and tem_numero and tem_especial:
        return "Forte"
    return "Média"


def cadastrar_senha(senhas, servico, senha):
    if servico in senhas:
        raise ValueError("Serviço já cadastrado!")
    senhas[servico] = senha
    forca = avaliar_forca(senha)
    print(f"Cadastrado! Força: {forca}")


def listar_servicos(senhas):
    if not senhas:
        print("Nenhum serviço cadastrado.")
        return
    for i, servico in enumerate(senhas, 1):
        print(f"[{i}] {servico}")


def buscar_senha(senhas, servico):
    if servico not in senhas:
        raise ValueError("Serviço não encontrado!")
    print(f"Senha: {senhas[servico]}")


def gerar_senha(tamanho):
    senha = ""
    for _ in range(tamanho):
        senha += random.choice(caracteres)
    return senha


def avaliar_todas(senhas):
    if not senhas:
        print("Nenhuma senha cadastrada.")
        return
    print("=== Força das Senhas ===")
    for servico, senha in senhas.items():
        forca = avaliar_forca(senha)
        print(f"  {servico:<15} → {forca}")


def exportar_relatorio(senhas):
    try:
        with open("senhas_relatorio.txt", "w") as f:
            f.write("=== Relatório de Senhas ===\n\n")
            for servico, senha in senhas.items():
                forca = avaliar_forca(senha)
                f.write(f"Serviço: {servico}\n")
                f.write(f"Senha:   {senha}\n")
                f.write(f"Força:   {forca}\n")
                f.write("-" * 30 + "\n")
        print("Relatório exportado com sucesso!")
    except Exception as e:
        print(f"Erro ao exportar: {e}")


senhas = {
    "gmail":       "MinhaS3nha!",
    "github":      "Dev@2024Seguro",
    "banco_dados": "db123",
}

while True:
    print("\n[1] Cadastrar senha")
    print("[2] Listar serviços")
    print("[3] Buscar senha por serviço")
    print("[4] Gerar senha aleatória")
    print("[5] Avaliar força de todas as senhas")
    print("[6] Exportar relatório")
    print("[7] Sair")

    opcao = input("\nEscolha uma opção: ")

    try:
        if opcao == "1":
            servico = input("Serviço: ").lower()
            senha   = input("Senha: ")
            cadastrar_senha(senhas, servico, senha)

        elif opcao == "2":
            listar_servicos(senhas)

        elif opcao == "3":
            servico = input("Serviço: ").lower()
            buscar_senha(senhas, servico)

        elif opcao == "4":
            tamanho = int(input("Tamanho da senha: "))
            senha_gerada = gerar_senha(tamanho)
            print(f"Senha gerada: {senha_gerada}")

        elif opcao == "5":
            avaliar_todas(senhas)

        elif opcao == "6":
            exportar_relatorio(senhas)

        elif opcao == "7":
            print("Encerrando...")
            break

        else:
            print("Opção inválida!")

    except ValueError as e:
        print(f"Erro: {e}")