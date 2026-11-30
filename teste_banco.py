# Importa a função consultar_tarefas do arquivo database.py.
# Essa função é responsável por consultar e recuperar todas as tarefas
# que estão cadastradas na tabela tarefa do banco de dados.

from database import consultar_tarefas


# Chama a função consultar_tarefas().
# Ela executa a consulta SQL no banco de dados e retorna as tarefas encontradas.
# O resultado retornado pela função é armazenado na variável tarefas.

tarefas = consultar_tarefas()


# len(tarefas) conta quantos elementos existem na variável tarefas.
# Como cada elemento representa uma tarefa, isso informa a quantidade
# de tarefas encontradas no banco de dados.
#
# print() exibe essa quantidade no terminal.
# O texto "tarefa(s) no banco" complementa a informação.

print(len(tarefas), "tarefa(s) no banco")


# Inicia um laço de repetição for.
# Ele percorre todos os elementos que estão armazenados na variável tarefas.
# A cada repetição, uma tarefa é atribuída à variável tarefa.

for tarefa in tarefas:

    # Exibe no terminal a tarefa correspondente à repetição atual.
    # Como tarefa representa um registro retornado pelo banco,
    # serão exibidas suas informações, como ID, nome, descrição,
    # categoria, prazo, prioridade e status.

    print(tarefa)