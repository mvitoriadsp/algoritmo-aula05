usuarios = {}

quantidade = int(input("Quantos usuários deseja cadastrar? "))

for i in range(quantidade):
    login = input("Digite o login: ")
    senha = input("Digite a senha: ")

    usuarios[login] = senha

print("--- LOGIN ---")

login_digitado = input("Login: ")
senha_digitada = input("Senha: ")

if login_digitado in usuarios:
    if usuarios[login_digitado] == senha_digitada:
        print("Login realizado com sucesso!")
    else:
        print("Senha incorreta!")
else:
    print("Usuário não encontrado!")