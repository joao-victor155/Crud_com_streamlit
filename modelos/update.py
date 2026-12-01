import streamlit as st

def Update(cursor, conexao):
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
    
    st.write("Atualizar um aluno:")
    
    aluno = st.text_input('Digite o nome do aluno:')
    
    curso_preferido = st.text_input('Informe o novo curso preferido do aluno:')
    
    if st.button('Atualizar curso'):
        if aluno and curso_preferido:
            comando = f'UPDATE alunos SET cursopreferido = {curso_preferido} WHERE nome = "{aluno}"'
            cursor.execute(comando)
            conexao.commit()
            st.success(f'O curso do aluno {aluno} foi atualizado para {curso_preferido}.')
        else:
            st.error("Por favor, insira um nome de produto válido e um valor maior que zero.")
