def cadastrar_ativo(ativos, nome, tipo, ip):
    for ativo in ativos:
        if ativo["ip"] == ip:
            raise ValueError("Erro: IP já cadastrado!")
    ativos.append({"nome": nome, "tipo": tipo, "ip": ip, "status": "ativo"})
    print("Cadastrado!")


def listar_ativos(ativos):
    if not ativos:
        print("Nenhum ativo cadastrado.")
        return
    for i, ativo in enumerate(ativos, 1):
        print(f"[{i}] {ativo['nome']} | {ativo['tipo']} | {ativo['ip']} | {ativo['status']}")


def buscar_por_ip(ativos, ip):
    for ativo in ativos:
        if ativo["ip"] == ip:
            return ativo
    return None


def alterar_status(ativos, ip, novo_status):
    ativo = buscar_por_ip(ativos, ip)
    if not ativo:
        raise ValueError("Ativo não encontrado.")
    ativo["status"] = novo_status
    print("Status atualizado!")


def remover_ativo(ativos, ip):
    ativo = buscar_por_ip(ativos, ip)
    if not ativo:
        raise ValueError("Ativo não encontrado.")
    ativos.remove(ativo)
    print("Ativo removido!")


ativos = [
    {"nome": "SRV-WEB01", "tipo": "servidor", "ip": "192.168.1.10", "status": "ativo"},
    {"nome": "PC-RH03",   "tipo": "estacao",  "ip": "192.168.1.45", "status": "ativo"},
    {"nome": "SW-CORE01", "tipo": "switch",   "ip": "192.168.1.1",  "status": "inativo"},
]

while True:
    print("\n[1] Cadastrar ativo")
    print("[2] Listar ativos")
    print("[3] Buscar por IP")
    print("[4] Alterar status")
    print("[5] Remover ativo")
    print("[6] Sair")

    opcao = input("\nEscolha uma opção: ")

    try:
        if opcao == "1":
            nome = input("Nome: ")
            tipo = input("Tipo (servidor/estacao/switch/roteador): ")
            ip   = input("IP: ")
            cadastrar_ativo(ativos, nome, tipo, ip)

        elif opcao == "2":
            listar_ativos(ativos)

        elif opcao == "3":
            ip = input("IP: ")
            ativo = buscar_por_ip(ativos, ip)
            if ativo:
                print(f"Nome: {ativo['nome']} | Tipo: {ativo['tipo']} | IP: {ativo['ip']} | Status: {ativo['status']}")
            else:
                print("Ativo não encontrado.")

        elif opcao == "4":
            ip = input("IP: ")
            novo_status = input("Novo status (ativo/inativo): ")
            alterar_status(ativos, ip, novo_status)

        elif opcao == "5":
            ip = input("IP: ")
            remover_ativo(ativos, ip)

        elif opcao == "6":
            print("Encerrando...")
            break

        else:
            print("Opção inválida!")

    except ValueError as e:
        print(f"Erro: {e}")