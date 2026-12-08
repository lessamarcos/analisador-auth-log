import re

contagem = {}
nome_arquivo = input("Digite o nome do arquivo: ")

try:
    with open(nome_arquivo) as arquivo:
        for linha in arquivo:
            if 'Failed password' in linha:
                achou = re.search(r'from (\d+\.\d+\.\d+\.\d+) port', linha)
                ip = achou.group(1)
                contagem[ip] = contagem.get(ip, 0) + 1
except FileNotFoundError:
    print("Arquivo não encontrado")


ordenado = sorted(contagem.items(), key=lambda item: item[1], reverse=True)
for ip, total in ordenado:
    if total >= 10:    
        print(f'{ip}: {total} ALERTA')
    else:
        print(f'{ip}: {total}')


                