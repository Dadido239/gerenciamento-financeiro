import tkinter as tk
from tkinter import ttk
from datetime import datetime

from database import Database
from views import FrameMenu, FrameAdicionar, FrameVisualizar
from popup import PopupGrafico


class App:
    """Controlador principal: gerencia navegação e conecta views com banco."""

    def __init__(self):
        self._db = Database()
        self._data_referencia = datetime.today().replace(day=1)
        self._popup: PopupGrafico | None = None

        self._janela = self._criar_janela()
        self._mes_var = tk.StringVar(value=self._data_referencia.strftime("%B / %Y"))

        self._frame_menu      = FrameMenu(self._janela, self._callbacks_menu())
        self._frame_adicionar = FrameAdicionar(self._janela, self._callbacks_adicionar())
        self._frame_visualizar = FrameVisualizar(self._janela, self._callbacks_visualizar(), self._mes_var)

        self._ir_para(self._frame_menu)

    # Janela

    @staticmethod
    def _criar_janela() -> tk.Tk:
        janela = tk.Tk()
        janela.title("Gerenciamento Financeiro")
        janela.geometry("1000x700")
        janela.minsize(800, 500)
        janela.grid_rowconfigure(0, weight=1)
        janela.grid_columnconfigure(0, weight=1)

        style = ttk.Style(janela)
        style.theme_use("alt")
        style.configure(".",             font=("Adwaita Sans", 12))
        style.configure("Titulo.TLabel", font=("Adwaita Sans", 20, "bold"))
        style.configure("Menu.TButton",  font=("Adwaita Sans", 13), padding=8)

        return janela

    # Navegação

    def _ir_para(self, frame: tk.Frame):
        for widget in self._janela.grid_slaves():
            widget.grid_forget()
        frame.grid(row=0, column=0, sticky="nsew")
        frame.grid_rowconfigure(0, weight=1)
        frame.grid_columnconfigure(0, weight=1)

    def _abrir_menu(self):
        self._frame_visualizar.resetar_ordem()
        self._atualizar_tabela()
        self._ir_para(self._frame_menu)

    def _abrir_adicionar(self):
        self._data_referencia = datetime.today().replace(day=1)
        self._frame_adicionar.resetar()
        self._ir_para(self._frame_adicionar)

    def _abrir_visualizar(self):
        self._atualizar_tabela()
        self._ir_para(self._frame_visualizar)

    # Dados / tabela

    def _atualizar_tabela(self):
        dados = self._db.buscar_por_mes(self._data_referencia)
        self._frame_visualizar.preencher(dados)

    def _atualizar_mes_var(self):
        self._mes_var.set(self._data_referencia.strftime("%B / %Y"))

    def _avancar_mes(self):
        m = self._data_referencia.month
        if m == 12:
            self._data_referencia = self._data_referencia.replace(year=self._data_referencia.year + 1, month=1)
        else:
            self._data_referencia = self._data_referencia.replace(month=m + 1)
        self._atualizar_mes_var()
        self._frame_visualizar.resetar_ordem()
        self._atualizar_tabela()

    def _voltar_mes(self):
        m = self._data_referencia.month
        if m == 1:
            self._data_referencia = self._data_referencia.replace(year=self._data_referencia.year - 1, month=12)
        else:
            self._data_referencia = self._data_referencia.replace(month=m - 1)
        self._atualizar_mes_var()
        self._frame_visualizar.resetar_ordem()
        self._atualizar_tabela()

    def _salvar_transacao(self, tipo, valor, data, desc):
        self._db.inserir(tipo, valor, data, desc)

    def _deletar_transacao(self, id_transacao: int):
        self._db.deletar(id_transacao)
        self._atualizar_tabela()

    def _ordenar(self, campo: str, sentido: str):
        dados = self._db.buscar_ordenado(self._data_referencia, campo, sentido)
        self._frame_visualizar.preencher(dados)

    def _filtrar_tipo(self, tipo: int):
        dados = self._db.buscar_por_tipo(self._data_referencia, tipo)
        self._frame_visualizar.preencher(dados)

    # Gráfico

    def _abrir_grafico(self):
        # Determina tipo com base na última filtragem (padrão: Saída = 0)
        tipo = 0
        if self._popup and self._popup.existe():
            self._popup.trazer_para_frente()
            return

        dados = self._db.buscar_grafico(self._data_referencia, tipo)
        self._popup = PopupGrafico(self._janela, dados, tipo)

    # Callbacks (dicts passados para as views)

    def _callbacks_menu(self) -> dict:
        return {
            "adicionar": self._abrir_adicionar,
            "ver":       self._abrir_visualizar,
            "sair":      self._janela.quit,
        }

    def _callbacks_adicionar(self) -> dict:
        return {
            "salvar": self._salvar_transacao,
            "voltar": self._abrir_menu,
        }

    def _callbacks_visualizar(self) -> dict:
        return {
            "voltar":        self._abrir_menu,
            "proximo_mes":   self._avancar_mes,
            "mes_anterior":  self._voltar_mes,
            "deletar":       self._deletar_transacao,
            "ordenar":       self._ordenar,
            "filtrar_tipo":  self._filtrar_tipo,
            "grafico":       self._abrir_grafico,
        }

    # Loop principal

    def run(self):
        self._janela.mainloop()
        self._db.fechar()
