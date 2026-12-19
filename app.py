# Exemplo de laboratório: login com consulta SQL parametrizada (versão corrigida).
# A versão vulnerável montava o SQL juntando o texto digitado:
#   query = f"SELECT * FROM users WHERE username = '{username}' AND password = '{password}'"
import sqlite3


def login(username, password):
    conn = sqlite3.connect("lab.db")
    cursor = conn.cursor()
    cursor.execute(
        "SELECT * FROM users WHERE username = ? AND password = ?",
        (username, password),
    )
    user = cursor.fetchone()
    conn.close()
    return user is not None
