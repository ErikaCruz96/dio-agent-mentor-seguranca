
# Sistema de cadastro de usuários

usuarios = {}

def cadastrar_usuario():

    usuario = input("Digite seu nome de usuário: ")
    senha = input("Digite sua senha: ")

    usuarios[usuario] = senha

    print("Usuário cadastrado com sucesso!")


def consultar_usuario():

    usuario = input("Digite o usuário que deseja consultar: ")

    if usuario in usuarios:
        print("Usuário:", usuario)
        print("Senha:", usuarios[usuario])
    else:
        print("Usuário não encontrado.")


cadastrar_usuario()
consultar_usuario()
