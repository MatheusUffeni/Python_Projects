frase = str(input('Digite uma frase:')).strip().upper()
palavras = frase.split()
junto = ''.join(palavras)
inverso = ''
for letra in range(len(junto) - 1, -1, -1):
    inverso += junto[letra]
if inverso == junto:
    print(f'A palavra {junto} é igual á {inverso}, por isso É PALÍNDROMA!')
else:
    print(f'A palavra {junto} é diferente de {inverso}, por isso NÃO É PALÍNDROMA!')

