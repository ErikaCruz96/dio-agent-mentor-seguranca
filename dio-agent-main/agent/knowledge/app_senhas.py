"""Cadastro e verificação simples de usuários, em memória."""

import getpass
import hashlib
import hmac
import secrets

ITERACOES_PBKDF2 = 600_000
TAMANHO_SAL = 16

# Armazena somente (sal, hash); os dados existem até o programa ser encerrado.
usuarios: dict[str, tuple[bytes, bytes]] = {}


def criar_hash_senha(senha: str, sal: bytes) -> bytes:
    """Deriva um hash de senha resistente a tentativas de adivinhação."""
    return hashlib.pbkdf2_hmac(
        "sha256",
        senha.encode("utf-8"),
        sal,
        ITERACOES_PBKDF2,
    )


def cadastrar_usuario() -> None:
    usuario = input("Digite seu nome de usuário: ").strip()
    if not usuario:
        print("O nome de usuário não pode ser vazio.")
        return
    if usuario in usuarios:
        print("Esse usuário já está cadastrado.")
        return

    senha = getpass.getpass("Digite sua senha: ")
    if not senha:
        print("A senha não pode ser vazia.")
        return

    sal = secrets.token_bytes(TAMANHO_SAL)
    usuarios[usuario] = (sal, criar_hash_senha(senha, sal))
    print("Usuário cadastrado com sucesso.")


def verificar_senha(usuario: str, senha: str) -> bool:
    """Confere a senha sem armazenar nem revelar o texto original."""
    credencial = usuarios.get(usuario)
    if credencial is None:
        return False

    sal, hash_armazenado = credencial
    hash_informado = criar_hash_senha(senha, sal)
    return hmac.compare_digest(hash_informado, hash_armazenado)


def consultar_usuario() -> None:
    usuario = input("Digite o usuário que deseja consultar: ").strip()
    senha = getpass.getpass("Digite a senha para confirmar: ")

    if verificar_senha(usuario, senha):
        print("Credenciais válidas para o usuário informado.")
    else:
        # Não informa se foi o usuário ou a senha que estava incorreto.
        print("Usuário ou senha inválidos.")


def main() -> None:
    cadastrar_usuario()
    consultar_usuario()


if __name__ == "__main__":
    main()
