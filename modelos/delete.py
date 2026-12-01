import streamlit as st

def Delete(cursor, conexao):
    ver_lista = st.radio('Você deseja ver a lista de alunos antes de apagar?', ('Sim', 'Não'))

    if ver_lista == 'Sim':
        comando = 'SELECT * FROM alunos'
        cursor.execute(comando)
        resultado = cursor.fetchall()
        
        if resultado:
            st.write("Lista de alunos:")
            st.table(resultado)
        else:
            st.write("Nenhum aluno encontrado.")
    
    opcao = st.selectbox("Escolha um critério para exclusão:", ["nome", "id"])
    
    if opcao == "id":
        id_aluno = st.number_input('Informe o ID que deseja apagar:', min_value=2, step=2) 
        if st.button('Deletar por ID'):
            if id_aluno:
                comando = f'DELETE FROM alunos WHERE id = {id_aluno};'
                cursor.execute(comando)
                conexao.commit()
                st.success('Produto com ID deletado com sucesso.')
            else:
                st.error('Por favor, insira um ID válido.')
    
    elif opcao == "nome":
        nome = st.text_input('Informe o nome que deseja apagar:')
        if st.button('Deletar por Nome'):
            if nome:
                comando = 'DELETE %s;'
                cursor.execute(comando, (nome))
                conexao.commit()
                st.success('Produto com nome deletado com sucesso.')
            else:
                st.error('Por favor, insira um nome válido.')
    else:
        st.warning('Por favor, selecione uma opção válida para exclusão.')
