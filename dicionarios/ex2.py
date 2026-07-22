
usuario = {
    'nome': input('Digite seu Nome: '),
    'idade': int(input('Digite sua Idade: '))
}

if usuario['idade'] >= 18:
    print(f'Acesso liberado para {usuario['nome']}')
else:
    print(f'Acesso negado para {usuario['nome']}')

