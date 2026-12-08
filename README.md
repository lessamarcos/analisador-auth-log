# Analisador de auth.log

Script em Python que lê um `auth.log` e mostra quais IPs mais erraram a senha, ajudando a identificar ataques de força bruta. IPs com 10 ou mais falhas são marcados com ALERTA, e o resultado é salvo em `relatorio.txt`.

## Como rodar

```bash
python main.py
```

Quando perguntar o nome do arquivo, digite `auth.log`.

## Exemplo de saída

```
45.33.12.201: 38 ALERTA
  usuários: marcos, test, oracle, guest, root, pi, ubuntu, admin
192.168.0.15: 6
  usuários: oracle, ubuntu, root, test
```

## O que aprendi

- Usar regex para extrair informações de um texto
- Entender melhor como os dicionários funcionam
- Trabalhar melhor com arquivos

> O `auth.log` deste repositório é fictício.