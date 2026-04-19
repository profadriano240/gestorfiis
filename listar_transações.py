import sqlite3
from tkinter import *
from tkinter import ttk, messagebox
from adicionar_transacoes import adicionar_transacoes

def listar_transacoes():
    # Toplevel é ideal para janelas pop-up (secundárias)
    janela_lista = Toplevel()
    janela_lista.title("Transações Listadas")
    janela_lista.geometry("800x600")

    # Frame para botões (organização visual)
    frame_botoes = Frame(janela_lista)
    frame_botoes.pack(fill=X, padx=10, pady=5)

    # Configuração da Tabela
    colunas = ("Data da Operação", "Ticker", "Tipo (c/v)", "Quantidade", "Preço Unitário (R$)", "Taxas (R$)")
    tree = ttk.Treeview(janela_lista, columns=colunas, show='headings')

    for col in colunas:
        tree.heading(col, text=col)
        tree.column(col, width=100, anchor=CENTER)
    
    # Scrollbar para o caso de muitos ativos
    scrollbar = ttk.Scrollbar(janela_lista, orient=VERTICAL, command=tree.yview)
    tree.configure(yscroll=scrollbar.set)
    
    tree.pack(side=LEFT, fill=BOTH, expand=True, padx=(10, 0), pady=10)
    scrollbar.pack(side=RIGHT, fill=Y, pady=10, padx=(0, 10))

    def carregar_dados():
        # Limpa a tabela antes de carregar para não duplicar itens
        for item in tree.get_children():
            tree.delete(item)
            
        # Conectar ao banco e buscar os dados
        try:
            banco = sqlite3.connect('fundos_imobiliarios.db')
            cursor = banco.cursor()
            cursor.execute("SELECT data_operacao, ticker, tipo, quantidade, preco_unitario, taxas FROM transacoes")
            rows = cursor.fetchall()

            for row in rows:
                tree.insert("", END, values=row)
            banco.close()

        except sqlite3.Error as e:
            messagebox.showerror("Erro", f"Erro ao acessar o banco de dados: {e}")
        finally:
            if banco:
                banco.close()

    def abrir_cadastro():
        # Abre a janela de cadastro
        janela_add = adicionar_transacoes()
        
        # O pulo do gato: o código para aqui até a janela de cadastro ser fechada
        janela_lista.wait_window(janela_add)
        
        # Assim que fechar, ele executa a atualização
        carregar_dados()
    
    # Botão que chama a função de abrir e aguardar
    ttk.Button(frame_botoes, text="Adicionar Transação", command=abrir_cadastro).pack(side=LEFT)

    # Carrega os dados pela primeira vez ao abrir a lista
    carregar_dados()