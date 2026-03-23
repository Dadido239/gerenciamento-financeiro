# Gerenciamento Financeiro

Aplicação desktop para controle de finanças pessoais, desenvolvida em Python com interface gráfica tkinter.

## Funcionalidades

- Adicionar transações de entrada e saída
- Visualizar transações por mês com navegação entre meses
- Ordenar por tipo, valor ou data
- Deletar transações
- Gráfico de pizza com distribuição das transações do mês

## Tecnologias

- **Python 3.11+**
- **tkinter** — interface gráfica (nativo do Python)
- **SQLite3** — banco de dados local (nativo do Python)
- **matplotlib** — geração de gráficos
- **tkcalendar** — seletor de data

## Instalação

**1. Clone o repositório**
```bash
git clone https://github.com/seu-usuario/gerenciamento-financeiro.git
cd gerenciamento-financeiro
```

**2. Crie um ambiente virtual (recomendado)**
```bash
python -m venv .venv

# Linux/macOS
source .venv/bin/activate

# Windows
.venv\Scripts\activate
```

**3. Instale as dependências**
```bash
pip install -r requirements.txt
```

**4. Execute**
```bash
python main.py
```

## Estrutura do projeto

```
gerenciamento_financeiro/
├── main.py        # Ponto de entrada
├── app.py         # Controlador principal — navegação e lógica
├── views.py       # Telas da aplicação (Menu, Adicionar, Visualizar)
├── database.py    # Acesso ao banco de dados SQLite
├── popup.py       # Janela do gráfico
├── utils.py       # Funções auxiliares de formatação
└── requirements.txt
```

## Observações

- O banco de dados (`Gastos.db`) é criado automaticamente na primeira execução, na mesma pasta do projeto
- As transações ficam armazenadas localmente — nenhum dado é enviado para a internet

# Se o tkinter não estiver disponível (Linux):
sudo apt install python3-tk
