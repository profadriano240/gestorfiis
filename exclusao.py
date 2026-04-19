def exclusao():
    import sqlite3

    banco = sqlite3.connect('fundos_imobiliarios.db')
    cursor = banco.cursor()

    escolha = input('Você quer a exclusão de um ATIVO ou de de uma TRANSAÇÃO (A/T)? ')

    if escolha == 'A' or escolha == 'a':
        cursor.execute("""
        SELECT ticker, setor FROM ativos
        """)

        for linha in cursor.fetchall():
            print(linha)

        print('\n')

        ticker_para_excluir = input('Qual TICKER você quer excluir? ')

        cursor.execute("""
        DELETE FROM ativos WHERE ticker = ?
        """, (ticker_para_excluir,))

        print('TICKET excluído com sucesso!')

    elif escolha == 'T' or escolha == 't':
        cursor.execute("""
        SELECT id, ticker, data_operacao, tipo, quantidade, preco_unitario, taxas FROM transacoes
        """)
        for linha in cursor.fetchall():
            print(linha)
        
        print('\n')

        id_para_excluir = input('Qual ID deseja excluir? ')

        cursor.execute("""
        DELETE FROM transacoes WHERE id = ?
        """, (id_para_excluir,))

        print('TRANSAÇÃO excluída com sucesso!')

    banco.commit()