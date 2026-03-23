import sqlite3
from datetime import datetime


class Database:
    DB_NAME = "Gastos.db"

    def __init__(self):
        self.con = sqlite3.connect(self.DB_NAME)
        self.cursor = self.con.cursor()
        self._criar_tabelas()

    def _criar_tabelas(self):
        self.cursor.execute("""
            CREATE TABLE IF NOT EXISTS transações (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                tipo INTEGER NOT NULL CHECK (tipo IN (0, 1)),
                valor REAL NOT NULL,
                data TEXT NOT NULL,
                descrição TEXT
            )
        """)
        self.con.commit()

    #Leitura

    def buscar_por_mes(self, data_referencia: datetime) -> list:
        data_str = data_referencia.strftime("%Y-%m")
        self.cursor.execute(
            "SELECT id, tipo, valor, data, descrição FROM transações "
            "WHERE strftime('%Y-%m', data) = ?",
            (data_str,),
        )
        return self.cursor.fetchall()

    def buscar_ordenado(self, data_referencia: datetime, campo: str, sentido: str) -> list:
        data_str = data_referencia.strftime("%Y-%m")
        self.cursor.execute(
            f"SELECT id, tipo, valor, data, descrição FROM transações "
            f"WHERE strftime('%Y-%m', data) = ? ORDER BY {campo} {sentido}",
            (data_str,),
        )
        return self.cursor.fetchall()

    def buscar_por_tipo(self, data_referencia: datetime, tipo: int) -> list:
        data_str = data_referencia.strftime("%Y-%m")
        self.cursor.execute(
            "SELECT id, tipo, valor, data, descrição FROM transações "
            "WHERE strftime('%Y-%m', data) = ? AND tipo = ?",
            (data_str, tipo),
        )
        return self.cursor.fetchall()

    def buscar_grafico(self, data_referencia: datetime, tipo: int) -> list:
        data_str = data_referencia.strftime("%Y-%m")
        self.cursor.execute(
            "SELECT descrição, SUM(valor) FROM transações "
            "WHERE strftime('%Y-%m', data) = ? AND tipo = ? GROUP BY descrição",
            (data_str, tipo),
        )
        return self.cursor.fetchall()

    #Escrita 

    def inserir(self, tipo: int, valor: float, data: str, descricao: str):
        self.cursor.execute(
            "INSERT INTO transações (tipo, valor, data, descrição) VALUES (?, ?, ?, ?)",
            (tipo, valor, data, descricao),
        )
        self.con.commit()

    def deletar(self, id_transacao: int):
        self.cursor.execute("DELETE FROM transações WHERE id = ?", (id_transacao,))
        self.con.commit()

    def fechar(self):
        self.con.close()
