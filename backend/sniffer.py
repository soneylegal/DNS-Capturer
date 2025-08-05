# PRIMEIRA PARTE - DESCOMENTE E EXECUTE ESTA SEÇÃO PARA IDENTIFICAR A INTERFACE DE REDE

# CÓDIGO DE DEPURAÇÃO PARA IDENTIFICAR O NOME DA SUA INTERFACE

# import os
# from scapy.all import get_if_list, conf
# import sys

# print("Iniciando depuração de interfaces...", flush=True)

# # Lista todas as interfaces de rede disponíveis
# interfaces = get_if_list()

# if not interfaces:
#     print("Nenhuma interface de rede encontrada.", file=sys.stderr, flush=True)
#     sys.exit(1)

# print("Interfaces de rede disponíveis:", flush=True)
# for i in interfaces:
#     print(f" - {i}", flush=True)

# print(f"\nInterface padrão do Scapy: {conf.iface}", flush=True)
# print("\nCopie o nome da sua interface de internet (Wi-Fi ou Ethernet) e use-o no próximo passo.", flush=True)

# sys.exit(0) # Termina o script

#SEGUNDA PARTE - DESCOMENTE E EXECUTE ESTA SEÇÃO PARA INICIAR O SNIFFER

# CÓDIGO FINAL E COMPLETO COM A FUNÇÃO DE SNIFFER ATIVA

# import os
# from scapy.all import sniff, DNSQR
# import sqlite3
# from datetime import datetime
# import sys

# db_path = os.path.join(os.path.dirname(__file__), "db.sqlite")

# print(f"Tentando abrir o banco de dados em: {db_path}", flush=True)

# if not os.path.exists(db_path):
#     try:
#         print("Arquivo do banco de dados não encontrado. Criando um novo...", flush=True)
#         with open(db_path, 'w') as f:
#             pass
#     except OSError as e:
#         print(f"Erro de permissão: Não foi possível criar o arquivo do banco de dados em {db_path}. Detalhes: {e}", file=sys.stderr, flush=True)
#         sys.exit(1)

# try:
#     conn = sqlite3.connect(db_path)
#     print("Conexão com o banco de dados bem-sucedida.", flush=True)
# except sqlite3.OperationalError as e:
#     print(f"Erro fatal: Não foi possível abrir o banco de dados. Verifique as permissões de arquivo. Detalhes: {e}", file=sys.stderr, flush=True)
#     sys.exit(1)

# cursor = conn.cursor()
# cursor.execute("CREATE TABLE IF NOT EXISTS dns_queries (domain TEXT, timestamp TEXT)")
# conn.commit()

# def process_packet(packet):
#     if packet.haslayer(DNSQR):
#         domain = packet[DNSQR].qname.decode()
#         timestamp = datetime.now().isoformat()
        
#         print(f"[{timestamp}] {domain}", flush=True)
        
#         cursor.execute("INSERT INTO dns_queries (domain, timestamp) VALUES (?, ?)", (domain, timestamp))
#         conn.commit()

# # Inicia o sniffer
# try:
#     print("Iniciando o sniffer de DNS...", flush=True)
    
#     # Adicionei esta linha para confirmar qual interface será usada
#     interface_to_use = r"\Device\NPF_{DCE...}" # Use sua própria interface aqui
#     print(f"Tentando capturar na interface: {interface_to_use}", flush=True)
    
#     sniff(iface=interface_to_use, filter="udp port 53", prn=process_packet, store=0)

# except Exception as e:
#     print(f"Erro no sniffer: {e}", file=sys.stderr, flush=True)
#     sys.exit(1)