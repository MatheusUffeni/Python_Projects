r = str(input('Qual é o seu sexo? [M/F]')).strip().upper()[0]
while r not in 'MF':
    r = str(input(f'Escreva uma resposta válida, a resposta {r} não existe.')).strip().upper()[0]
if r == 'M':
    print(f'Ótimo, você é do sexo Masculino')
if r == 'F':
    print('Legal, você é do sexo Feminino')