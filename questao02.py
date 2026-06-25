usuarios = []
senhas = []

quantidade = int(input("Quantos usuários deseja cadastrar? "))

for i in range(quantidade):
    login = input("Digite o login: ")
    senha = input("Digite a senha: ")

    usuarios.append(login)
    senhas.append(senha)

print("--- LOGIN ---")

login_digitado = input("Login: ")
senha_digitada = input("Senha: ")

if login_digitado in usuarios:
    posicao = usuarios.index(login_digitado)

    if senhas[posicao] == senha_digitada:
        print("Login realizado com sucesso!")
    else:
        print("Senha incorreta!")
else:
    print("Usuário não encontrado!")