from datetime import datetime


def tipo_label(tipo: int) -> str:
    return "Entrada" if tipo == 1 else "Saída"


def data_para_exibicao(data_db: str) -> str:
    """'2025-01-15'  →  '15/01/2025'"""
    return datetime.strptime(data_db, "%Y-%m-%d").strftime("%d/%m/%Y")


def data_para_db(data_usuario: str) -> str:
    """'15/01/2025'  →  '2025-01-15'"""
    return datetime.strptime(data_usuario, "%d/%m/%Y").strftime("%Y-%m-%d")
