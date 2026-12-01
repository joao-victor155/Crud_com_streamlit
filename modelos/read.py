import streamlit as st

def Read(cursor, conexao):
    comando = 'SELECT * FROM alunos'
    cursor.execute(comando)
    resultado = cursor.fetchall()
    
    if resultado:
        st.write("Lista de alunos:")
        st.table(resultado)
    else:
        st.write("Nenhum aluno encontrado.")

