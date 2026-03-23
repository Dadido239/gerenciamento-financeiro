import tkinter as tk
from tkinter import ttk
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg

from utils import tipo_label


class PopupGrafico:
    """Janela popup com gráfico de pizza das transações do mês."""

    def __init__(self, master: tk.Tk, dados: list, tipo: int):
        self._janela = tk.Toplevel(master)
        self._janela.title(tipo_label(tipo))
        self._janela.resizable(False, False)
        self._janela.protocol("WM_DELETE_WINDOW", self.fechar)

        self._build(dados)

    def _build(self, dados: list):
        nomes  = [row[0] for row in dados]
        valores = [row[1] for row in dados]

        fig, ax = plt.subplots(figsize=(5, 4), dpi=100)
        ax.pie(valores, labels=nomes, autopct="%1.1f%%", pctdistance=1.5, labeldistance=1)

        canvas = FigureCanvasTkAgg(fig, master=self._janela)
        canvas.draw()
        canvas.get_tk_widget().pack()

        ttk.Button(self._janela, text="Fechar", command=self.fechar).pack()

    def fechar(self):
        self._janela.destroy()

    def existe(self) -> bool:
        return self._janela.winfo_exists()

    def trazer_para_frente(self):
        self._janela.lift()
