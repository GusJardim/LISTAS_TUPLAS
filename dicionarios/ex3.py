
login_correto = {
    'usuario': 'Gustavo',
    'senha': 1234
}

login_usuario = {
    'usuario': input('Usuario: '),
    'senha': int(input('Senha: '))
}

if login_usuario == login_correto:
    print('Login bem-sucedido')
else:
    print('Usuario ou senha incorretos')