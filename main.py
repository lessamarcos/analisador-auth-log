import re
  
def analisar(nome_arquivo):
    contagem = {}
    usuarios = {}
    with open(nome_arquivo) as arquivo:
        for linha in arquivo:
            if 'Failed password' in linha:
                achou = re.search(r'from (\d+\.\d+\.\d+\.\d+) port', linha)
                usuario = re.search(r"(\S+) from", linha)
                nome = usuario.group(1)
                ip = achou.group(1)
                contagem[ip] = contagem.get(ip, 0) + 1
                usuarios[ip] = usuarios.get(ip, set())
                usuarios[ip].add(nome)
    return contagem, usuarios

def gerar_relatorio(contagem, usuarios):
    ordenado = sorted(contagem.items(), key=lambda item: item[1], reverse=True)
    with open('relatorio.txt', 'w') as saida:
        for ip, total in ordenado:
            if total >= 10:    
                print(f'{ip}: {total} ALERTA')
                saida.write(f'{ip}: {total} ALERTA\n')
            else:
                print(f'{ip}: {total}')
                saida.write(f'{ip}: {total}\n')
            print(f" usuários: {', '.join(usuarios[ip])}")
            saida.write(f" usuários: {', '.join(usuarios[ip])}\n")

def main():
    nome_arquivo = input("Digite o nome do arquivo: ")
    try:
        contagem, usuarios = analisar(nome_arquivo)
    except FileNotFoundError:
        print('arquivo não encontrado')
        return
    gerar_relatorio(contagem, usuarios)

main()