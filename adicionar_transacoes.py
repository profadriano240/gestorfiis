import sqlite3
from tkinter import *
from tkinter import ttk, messagebox

def adicionar_transacoes():
    def salvar_no_banco():
        # 1. Captura os dados apenas quando o botão for clicado
        ticker = ticker_tkinter.get().upper().strip()
        data_operacao = data_operacao_tkinter.get().strip()
        tipo = tipo_tkinter.get().strip()
        quantidade = quantidade_tkinter.get().strip()
        preco_unitario = preco_unitario_tkinter.get().strip()
        taxas = taxas_tkinter.get().strip()

        if not ticker or not data_operacao or not tipo or not quantidade or not preco_unitario:
            messagebox.showwarning("Aviso", "Por favor, preencha todos os campos!")
            return

        try:
            banco = sqlite3.connect('fundos_imobiliarios.db')
            cursor = banco.cursor()
            
            # Cria a tabela caso ela não exista (prevenção de erros)
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS ativos (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    ticker TEXT NOT NULL,
                    data_operacao TEXT NOT NULL,
                    tipo TEXT NOT NULL,
                    quantidade TEXT NOT NULL,
                    preco_unitario TEXT NOT NULL,
                    taxas TEXT NOT NULL
                )
            """)

            cursor.execute("INSERT INTO transacoes (ticker, data_operacao, tipo, quantidade, preco_unitario, taxas) VALUES (?, ?, ?, ?, ?, ?)", (ticker, data_operacao, tipo, quantidade, preco_unitario, taxas))
            banco.commit()
            banco.close()

            if tipo == "c":
                messagebox.showinfo("Sucesso", f"A COMPRA gravada com sucesso!")
                janela.destroy() # Fecha a janelinha após salvar
            if tipo == "v":
                messagebox.showinfo("Sucesso", f"A VENDA gravada com sucesso!")
                janela.destroy() # Fecha a janelinha após salvar
        
        except Exception as e:
            messagebox.showerror("Erro", f"Erro ao gravar no banco: {e}")

    # Configuração da Janela (Toplevel)
    janela = Toplevel()
    janela.title("Adicionar Transação")
    janela.geometry("250x350")

    frm = ttk.Frame(janela, padding=20)
    frm.pack(fill=BOTH, expand=True)

    # Interface UI
    ttk.Label(frm, text="TICKER do FII:").pack()
    ticker_tkinter = ttk.Entry(frm)
    ticker_tkinter.pack()

    ttk.Label(frm, text="Data da Operação (AAAA-MM-DD):").pack()
    data_operacao_tkinter = ttk.Entry(frm)
    data_operacao_tkinter.pack()

    ttk.Label(frm, text="Tipo:").pack()
    tipo_tkinter = ttk.Entry(frm)
    tipo_tkinter.pack()

    ttk.Label(frm, text="Quantidade:").pack()
    quantidade_tkinter = ttk.Entry(frm)
    quantidade_tkinter.pack()

    ttk.Label(frm, text="Preço Unitário:").pack()
    preco_unitario_tkinter = ttk.Entry(frm)
    preco_unitario_tkinter.pack()

    ttk.Label(frm, text="Taxas:").pack()
    taxas_tkinter = ttk.Entry(frm)
    taxas_tkinter.pack()

    ttk.Separator(frm, orient=HORIZONTAL).pack(fill=X, pady=10)

    # Botão para disparar a função de salvamento
    btn_salvar = ttk.Button(frm, text="Salvar Transação", command=salvar_no_banco)
    btn_salvar.pack()

    return janela