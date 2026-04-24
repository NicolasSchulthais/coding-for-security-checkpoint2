def parsear_log(log):
    partes = log.split("] [")
    if len(partes) < 3:
        raise ValueError("Log malformado")

    nivel = partes[1]
    if nivel not in ("INFO", "WARNING", "ERROR"):
        raise ValueError("Nível inválido")

    resto = partes[2]
    if "IP: " not in resto:
        raise ValueError("IP não encontrado")

    mensagem, ip = resto.split(" - IP: ")
    mensagem = mensagem.strip("]").strip()
    ip = ip.strip()

    return nivel, ip, mensagem


def analisar_logs(logs):
    contagem = {"INFO": 0, "WARNING": 0, "ERROR": 0}
    erros_por_ip = {}
    malformados = 0

    for log in logs:
        try:
            nivel, ip, mensagem = parsear_log(log)
            contagem[nivel] += 1
            if nivel == "ERROR":
                erros_por_ip[ip] = erros_por_ip.get(ip, 0) + 1
        except ValueError:
            malformados += 1

    print("=== Relatório de Logs ===")
    print(f"INFO:    {contagem['INFO']} eventos")
    print(f"WARNING: {contagem['WARNING']} eventos")
    print(f"ERROR:   {contagem['ERROR']} eventos")
    print(f"Logs malformados: {malformados}")

    if erros_por_ip:
        ip_mais_erros = max(erros_por_ip, key=lambda ip: erros_por_ip[ip])
        print(f"\nIP com mais erros: {ip_mais_erros} ({erros_por_ip[ip_mais_erros]} erros)")

        print("\nDetalhamento de erros:")
        for ip, qtd in sorted(erros_por_ip.items(), key=lambda x: x[1], reverse=True):
            erro = "erro" if qtd == 1 else "erros"
            print(f"  {ip:<15} → {qtd} {erro}")


logs = [
    "[2025-02-20 08:15:01] [INFO] Login ok - IP: 192.168.1.10",
    "[2025-02-20 08:15:03] [WARNING] Area restrita - IP: 10.0.0.5",
    "[2025-02-20 08:15:10] [ERROR] Falha auth - IP: 185.220.101.1",
    "[2025-02-20 08:15:15] [INFO] Arquivo acessado - IP: 192.168.1.10",
    "[2025-02-20 08:15:22] [ERROR] Conexao recusada - IP: 185.220.101.1",
    "[2025-02-20 08:15:30] [WARNING] Certificado SSL - IP: 172.16.0.3",
    "[2025-02-20 08:15:35] [ERROR] Falha auth - IP: 10.0.0.5",
    "log malformado sem formato correto",
    "[2025-02-20 08:15:45] [ERROR] Timeout - IP: 185.220.101.1",
    "[2025-02-20 08:15:50] [WARNING] CPU alta - IP: 192.168.1.20",
    "[2025-02-20 08:16:01] [ERROR] Falha auth - IP: 185.220.101.1",
    "[2025-02-20 08:16:05] [INFO] Firewall ok - IP: 192.168.1.10",
]

analisar_logs(logs)