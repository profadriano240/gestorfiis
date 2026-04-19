import sqlite3

banco = sqlite3.connect('fundos_imobiliarios.db')
cursor = banco.cursor()

# 1. Tabela de Cadastro (Ativos)
cursor.execute("""
CREATE TABLE IF NOT EXISTS ativos (
    ticker VARCHAR(10) PRIMARY KEY,
    setor VARCHAR(50)
)
""")

# 2. Tabela de Movimentação (Compras e Vendas)
cursor.execute("""
CREATE TABLE IF NOT EXISTS transacoes (
    id INTEGER PRIMARY KEY AUTOINCREMENT, 
    ticker VARCHAR(10),
    data_operacao DATE,
    tipo CHAR(1),
    quantidade INTEGER,
    preco_unitario DECIMAL(10, 2), 
    taxas DECIMAL(10, 2) DEFAULT 0,
    FOREIGN KEY (ticker) REFERENCES ativos(ticker)
)
""")

banco.commit()
print("Tabelas criadas com secesso!")