import tkinter as tk
from tkinter import ttk, messagebox
from datetime import datetime
import tkcalendar

from utils import tipo_label, data_para_exibicao, data_para_db

# Tela de menu principal

class FrameMenu(tk.Frame):
    def __init__(self, master, callbacks: dict):
        super().__init__(master)

        self.grid_rowconfigure(0, weight=1)
        self.grid_rowconfigure(2, weight=1)
        self.grid_columnconfigure(0, weight=1)

        container = tk.Frame(self)
        container.grid(row=1, column=0)

        ttk.Label(
            container,
            text="Bem vindo!\n\nO que deseja fazer?",
            style="Titulo.TLabel",
        ).grid(row=0, column=0, pady=20)

        ttk.Button(
            container, text="Adicionar transação",
            command=callbacks["adicionar"],
            style="Menu.TButton",
        ).grid(row=1, column=0, sticky="nsew", padx=5, pady=5)

        ttk.Button(
            container, text="Ver",
            command=callbacks["ver"],
            style="Menu.TButton",
        ).grid(row=2, column=0, sticky="nsew", padx=5, pady=5)

        ttk.Button(
            container, text="Sair",
            command=callbacks["sair"],
            style="Menu.TButton",
        ).grid(row=3, column=0, sticky="nsew", padx=5, pady=5)

# Tela de adicionar transação

class FrameAdicionar(tk.Frame):
    def __init__(self, master, callbacks: dict):
        super().__init__(master)
        self._callbacks = callbacks
        self._build()

    def _build(self):
        self.grid_rowconfigure(0, weight=1)
        self.grid_rowconfigure(2, weight=1)
        self.grid_columnconfigure(0, weight=1)

        container = tk.Frame(self)
        container.grid(row=1, column=0)

        self._tipo_var = tk.IntVar(value=0)
        self._valor_var = tk.StringVar()
        self._data_var = tk.StringVar()
        self._desc_var = tk.StringVar()

        ttk.Label(container, text="Tipo").grid(row=0, column=0, sticky="w", padx=5, pady=5)
        ttk.Radiobutton(container, text="Entrada", variable=self._tipo_var, value=1).grid(row=0, column=1)
        ttk.Radiobutton(container, text="Saída",   variable=self._tipo_var, value=0).grid(row=0, column=2)

        ttk.Label(container, text="Valor").grid(row=1, column=0, sticky="w", padx=5)
        ttk.Entry(container, textvariable=self._valor_var).grid(row=1, column=1, columnspan=2, sticky="nsew")

        ttk.Label(container, text="Data").grid(row=2, column=0, sticky="w", padx=5)
        tkcalendar.DateEntry(container, textvariable=self._data_var, date_pattern='dd/MM/yyyy').grid(row=2, column=1, columnspan=2, sticky="nsew")

        ttk.Label(container, text="Descrição").grid(row=3, column=0, sticky="w", padx=5)
        ttk.Entry(container, textvariable=self._desc_var).grid(row=3, column=1, columnspan=2, sticky="nsew")

        ttk.Button(container, text="Salvar", command=self._salvar).grid(row=5, column=0, columnspan=3, padx=5, pady=5, sticky="e")
        ttk.Button(container, text="Voltar", command=self._callbacks["voltar"]).grid(row=5, column=0, columnspan=3, padx=5, pady=5, sticky="w")

    def _salvar(self):
        try:
            tipo   = self._tipo_var.get()
            valor  = float(self._valor_var.get())
            data   = data_para_db(self._data_var.get())
            desc   = self._desc_var.get()

            if not data:
                raise ValueError("Data vazia")

            self._callbacks["salvar"](tipo, valor, data, desc)
            messagebox.showinfo("Sucesso!", "Transação Adicionada!")

        except ValueError:
            messagebox.showinfo("Erro", "Insira dados válidos e tente novamente")

    def resetar(self):
        """Limpa os campos ao abrir a tela novamente."""
        self._tipo_var.set(0)
        self._valor_var.set("")
        self._desc_var.set("")


# Tela de visualização / tabela

class FrameVisualizar(tk.Frame):
    def __init__(self, master, callbacks: dict, mes_var: tk.StringVar):
        super().__init__(master)
        self._callbacks = callbacks
        self._ordem = {"campo": None, "direcao": True}  # True = ASC

        self._build(mes_var)

    # Construção

    def _build(self, mes_var: tk.StringVar):
        self.grid_rowconfigure(1, weight=1)
        self.grid_columnconfigure(0, weight=1)

        # Linha de cabeçalho (mês)
        ttk.Button(self, text="🡄", command=self._callbacks["mes_anterior"]).grid(row=0, column=0, sticky="w")
        ttk.Label(self, textvariable=mes_var).grid(row=0, column=0)
        ttk.Button(self, text="🡆", command=self._callbacks["proximo_mes"]).grid(row=0, column=0, sticky="e")

        # Tabela
        self.tabela = ttk.Treeview(
            self,
            columns=("id", "tipo", "valor", "data", "descrição"),
            show="headings",
        )
        self.tabela.column("id", width=0, stretch=False)
        self.tabela.heading("id", text="")
        self.tabela.grid(row=1, column=0, sticky="nsew")

        self._resetar_headings()

        scrollbar = ttk.Scrollbar(self, orient="vertical", command=self.tabela.yview)
        self.tabela.configure(yscrollcommand=scrollbar.set)
        scrollbar.grid(row=1, column=1, sticky="ns")

        # Linha de rodapé
        ttk.Button(self, text="Voltar",     command=self._callbacks["voltar"]).grid(row=2, column=0, sticky="w")
        ttk.Button(self, text="Deletar",    command=self._deletar).grid(row=2, column=0)
        ttk.Button(self, text="Ver Gráfico", command=self._callbacks["grafico"]).grid(row=2, column=0, sticky="e")

    # Headings / ordenação

    def _resetar_headings(self):
        self.tabela.heading("tipo",     text="Tipo",     command=self._ordenar_tipo)
        self.tabela.heading("valor",    text="Valor",    command=lambda: self._ordenar_campo("valor"))
        self.tabela.heading("data",     text="Data",     command=lambda: self._ordenar_campo("data"))
        self.tabela.heading("descrição", text="Descrição")

    def _ordenar_campo(self, campo: str):
        if self._ordem["campo"] != campo:
            self._ordem["campo"]   = campo
            self._ordem["direcao"] = True
        else:
            self._ordem["direcao"] = not self._ordem["direcao"]

        sentido = "ASC" if self._ordem["direcao"] else "DESC"
        seta    = "▲"  if self._ordem["direcao"] else "▼"

        self._resetar_headings()
        self.tabela.heading(campo, text=f"{campo.capitalize()} {seta}",
                            command=lambda: self._ordenar_campo(campo))
        self._callbacks["ordenar"](campo, sentido)

    def _ordenar_tipo(self):
        if self._ordem["campo"] != "tipo":
            self._ordem["campo"]   = "tipo"
            self._ordem["direcao"] = True
        else:
            self._ordem["direcao"] = not self._ordem["direcao"]

        tipo_filtro = 0 if self._ordem["direcao"] else 1
        label       = "Saída" if self._ordem["direcao"] else "Entrada"

        self._resetar_headings()
        self.tabela.heading("tipo", text=f"Tipo: {label}", command=self._ordenar_tipo)
        self._callbacks["filtrar_tipo"](tipo_filtro)

    # Atualização de dados

    def preencher(self, dados: list):
        self.tabela.delete(*self.tabela.get_children())
        for id_, tipo, valor, data, desc in dados:
            self.tabela.insert(
                "", "end",
                values=(id_, tipo_label(tipo), f"{valor:.2f}", data_para_exibicao(data), desc),
            )

    def resetar_ordem(self):
        self._ordem = {"campo": None, "direcao": True}
        self._resetar_headings()

    # Ações
    def _deletar(self):
        selecionado = self.tabela.selection()
        if not selecionado:
            return

        confirmar = messagebox.askyesno("Confirmar", "Tem certeza que deseja deletar esta transação?")
        if not confirmar:
            return

        id_transacao = self.tabela.item(selecionado)["values"][0]
        self._callbacks["deletar"](id_transacao)
