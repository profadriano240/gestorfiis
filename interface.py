from tkinter import *
from tkinter import ttk
from listar_ativos import listar_ativos
from adicionar_ativos import adicionar_ativos
from listar_transações import listar_transacoes
from adicionar_transacoes import adicionar_transacoes

# 1. Criação da instância raiz (a janela principal)
root = Tk()
root.title("Gestor FII") # Sugestão: adicionar título

# 2. Criação de um Frame (container)
# O Frame ajuda a organizar os widgets (rótulos, botões) dentro da janela.
frm = ttk.Frame(root, padding=10) # padding adiciona espaçamento interno
frm.grid()

# 3. Adição de Widgets (Componentes)
# ttk.Label: Exibe o texto "Gerenciamento dos Investimentos em FII's"
# grid(column=0, row=0): Posiciona o label na primeira linha e primeira coluna.
ttk.Label(frm, text="Gerenciamento dos Investimentos em FII's").grid(column=0, row=0)

# ttk.Button: Cria botões.
# command=root.destroy: Atualmente, ambos os botões fecham o aplicativo.
ttk.Button(frm, text="Listar Ativos", command=listar_ativos).grid(column=0, row=1, sticky="EW", pady=2)
ttk.Button(frm, text="Adicionar Ativos", command=adicionar_ativos).grid(column=0, row=2, sticky="EW", pady=2)
ttk.Button(frm, text="Listar Transações", command=listar_transacoes).grid(column=0, row=3, sticky="EW", pady=2)
ttk.Button(frm, text="Adicionar Transações", command=adicionar_transacoes).grid(column=0, row=4, sticky="EW", pady=2)

# 4. Inicia o loop de eventos
# Mantém a janela aberta e aguarda interações do usuário.
root.mainloop()