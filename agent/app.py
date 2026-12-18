import sqlite3
from contextlib import closing


def fazer_login(usuario, senha):
    """Valida as credenciais sem interpolar dados na consulta SQL."""
    if not isinstance(usuario, str) or not isinstance(senha, str):
        return "Acesso negado"

    if not usuario or not senha:
        return "Acesso negado"

    # Placeholders mantêm os valores como dados, nunca como parte do SQL.
    with closing(sqlite3.connect("usuarios.db")) as conn:
        resultado = conn.execute(
            "SELECT 1 FROM usuarios WHERE usuario = ? AND senha = ? LIMIT 1",
            (usuario, senha),
        ).fetchone()

    return "Acesso concedido" if resultado else "Acesso negado"