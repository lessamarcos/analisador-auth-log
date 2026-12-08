import re

contagem = {}

with open('auth.log') as arquivo:
    for linha in arquivo:
        if 'Failed password' in linha:
            achou = re.search(r'from (\d+\.\d+\.\d+\.\d+) port', linha)
            ip = achou.group(1)
            contagem[ip] = contagem.get(ip, 0) + 1

ordenado = sorted(contagem.items(), key=lambda item: item[1], reverse=True)
for ip, total in ordenado:
    print(f'{ip}: {total}')

                