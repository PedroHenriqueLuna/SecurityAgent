import hashlib
import hmac
import os
import sqlite3

DB_PATH = "banco_de_dados.db"

# Parâmetros do scrypt (ajustáveis; n=2**14 é um custo razoável na maioria dos servidores).
_SCRYPT_N = 2**14
_SCRYPT_R = 8
_SCRYPT_P = 1
_DKLEN = 32


def hash_password(senha, salt=None):
    """Gera um hash scrypt com salt aleatório de 16 bytes."""
    if salt is None:
        salt = os.urandom(16)
    dk = hashlib.scrypt(
        senha.encode("utf-8"),
        salt=salt,
        n=_SCRYPT_N,
        r=_SCRYPT_R,
        p=_SCRYPT_P,
        dklen=_DKLEN,
    )
    return f"scrypt${_SCRYPT_N}${_SCRYPT_R}${_SCRYPT_P}${salt.hex()}${dk.hex()}"


def verify_password(senha, armazenado):
    """Compara a senha com o hash usando comparação em tempo constante."""
    try:
        algoritmo, n, r, p, salt_hex, hash_hex = armazenado.split("$")
        if algoritmo != "scrypt":
            return False
        sal = bytes.fromhex(salt_hex)
        esperado = bytes.fromhex(hash_hex)
        calculado = hashlib.scrypt(
            senha.encode("utf-8"),
            salt=sal,
            n=int(n),
            r=int(r),
            p=int(p),
            dklen=len(esperado),
        )
        return hmac.compare_digest(calculado, esperado)
    except (ValueError, TypeError, AttributeError):
        return False


# Hash fictício usado para equalizar o tempo de resposta quando o usuário não existe,
# evitando que a API permita enumerar contas válidas por timing.
_DUMMY_HASH = hash_password("senha-nao-existe")


def fazer_login(usuario, senha):
    if not isinstance(usuario, str) or not isinstance(senha, str):
        return "Acesso Negado."

    conexao = sqlite3.connect(DB_PATH)
    try:
        cursor = conexao.cursor()
        # Parâmetros bindados (?): o valor do usuário nunca é interpretado como SQL.
        cursor.execute(
            "SELECT password FROM usuarios WHERE username = ?",
            (usuario,),
        )
        linha = cursor.fetchone()
    finally:
        conexao.close()

    if linha is None:
        verify_password(senha, _DUMMY_HASH)
        return "Acesso Negado."

    if verify_password(senha, linha[0]):
        return "Acesso Permitido!"
    return "Acesso Negado."