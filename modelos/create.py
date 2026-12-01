import streamlit as st

def Create(cursor, conexao):
    st.write("Cadastro de novo aluno")
    
    nome = st.text_input('Informe o nome do nome:')
    
    id = st.text_input('Informe o id do aluno: ')
    
    if st.button('Cadastrar Aluno'):
        if nome and id:
            comando = 'INSERT INTO alunos (nome, id) VALUES(%s, %s)'
            cursor.execute(comando, (nome, id))
            conexao.commit()
            st.success('Produto cadastrado com sucesso.')
        else:
            st.error("Por favor, insira um nome válido e um preço maior que zero.")
