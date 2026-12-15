import sqlite3
import hashlib
import hmac


def fazer_login(usuario, senha):

    try:
        conexao = sqlite3.connect("banco_de_dado.db")
        cursor = conexao.cursor()

        # Consulta parametrizada: impede SQL Injection
        query = """
            SELECT salt, password_hash
            FROM usuarios
            WHERE username = ?
        """

        cursor.execute(query, (usuario,))
        resultado = cursor.fetchone()

        conexao.close()

        if resultado is None:
            return "Acesso Negado."

        salt, password_hash = resultado

        # Gera o hash da senha informada
        senha_hash = hashlib.pbkdf2_hmac(
            "sha256",
            senha.encode("utf-8"),
            bytes.fromhex(salt),
            600000
        ).hex()

        # Compara os hashes de forma segura
        if hmac.compare_digest(senha_hash, password_hash):
            return "Acesso Permitido!"

        return "Acesso Negado."

    except sqlite3.Error:
        return "Erro ao realizar autenticação."