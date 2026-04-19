import sqlite3
from tkinter import *
from tkinter import ttk, messagebox

def adicionar_ativos():
    def salvar_no_banco():
        # 1. Captura os dados apenas quando o botão for clicado
        ticker = ticker_tkinter.get().upper().strip()
        setor = setor_tkinter.get().strip()

        if not ticker or not setor:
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
                    setor TEXT NOT NULL
                )
            """)

            cursor.execute("INSERT INTO ativos (ticker, setor) VALUES (?, ?)", (ticker, setor))
            banco.commit()
            banco.close()

            messagebox.showinfo("Sucesso", f"Ativo {ticker} gravado com sucesso!")
            janela.destroy() # Fecha a janelinha após salvar
            
        except Exception as e:
            messagebox.showerror("Erro", f"Erro ao gravar no banco: {e}")

    # Configuração da Janela (Toplevel)
    janela = Toplevel()
    janela.title("Adicionar Ativos")
    janela.geometry("300x250")

    frm = ttk.Frame(janela, padding=20)
    frm.pack(fill=BOTH, expand=True)

    # Interface UI
    ttk.Label(frm, text="TICKER do FII:").pack()
    ticker_tkinter = ttk.Entry(frm)
    ticker_tkinter.pack()

    ttk.Label(frm, text="SETOR:").pack()
    setor_tkinter = ttk.Entry(frm)
    setor_tkinter.pack()

    # Botão para disparar a função de salvamento
    btn_salvar = ttk.Button(frm, text="Salvar Ativo", command=salvar_no_banco)
    btn_salvar.pack()

    return janela