
# =============================================================
# 1. IMPORTAÇÕES
# =============================================================

# Importa o módulo mysql.connector.
# Ele permite que o Python estabeleça uma conexão com o MySQL
# e execute comandos SQL no banco de dados.
import mysql.connector

# Importa Error, que representa os erros relacionados
# às operações realizadas pelo MySQL.
# Será utilizado para identificar e tratar possíveis falhas.
from mysql.connector import Error


# =============================================================
# 2. FUNÇÃO DE CONEXÃO COM O BANCO DE DADOS
# =============================================================

# Define a função conectar().
# Sua responsabilidade é estabelecer a comunicação entre
# a aplicação Python e o banco de dados MySQL.
def conectar():

    # TRY indica que o Python tentará executar o código.
    # Caso ocorra algum erro, ele poderá ser tratado pelo EXCEPT.
    try:

        # MYSQL.CONNECTOR.CONNECT estabelece a conexão com o MySQL.
        # Os parâmetros identificam o servidor e o banco de dados.
        conexao = mysql.connector.connect(

            host="localhost",     # Endereço do servidor MySQL.
            user="root",          # Nome do usuário do banco de dados.
            password="senai",     # Senha utilizada para acessar o MySQL.
            database="estodolist" # Nome do banco de dados utilizado.
        )

        # Cria um cursor a partir da conexão estabelecida.
        # O cursor é responsável por executar comandos SQL.

        # DICTIONARY=TRUE faz com que os resultados das consultas
        # sejam retornados no formato de dicionários (DICT).
        # Assim, podemos acessar os dados pelos nomes das colunas.
        cursor = conexao.cursor(dictionary=True)

        # RETURN devolve duas informações para quem chamou a função:
        # 1. conexao: comunicação estabelecida com o banco.
        # 2. cursor: ferramenta utilizada para executar comandos SQL.
        return conexao, cursor

    # EXCEPT captura erros do MySQL que podem acontecer
    # durante a tentativa de conexão.
    except Error as erro:

        # PRINT exibe a mensagem de erro no terminal.
        # O F permite inserir o conteúdo da variável erro no texto.
        print(f"ERRO! Falha ao se conectar com o banco de dados: {erro}")

        # Se a conexão falhar, retorna None nas duas variáveis.
        # NONE representa a ausência de um objeto.
        return None, None


# =============================================================
# 3. FUNÇÃO PARA INSERIR UMA TAREFA
# =============================================================

# Define a função responsável por cadastrar uma nova tarefa.
# Recebe cinco parâmetros com as informações da tarefa.
def inserir_tarefa(nome_tarefa, descricao, categoria, data_prazo, prioridade):

    # Chama a função conectar() para acessar o banco de dados.
    # Recebe a conexão e o cursor.
    conexao, cursor = conectar()

    # Verifica se a conexão falhou.
    # Se conexao for None, não será possível executar o cadastro.
    if conexao is None:

        # Retorna False para informar que a operação não funcionou.
        return False

    # TRY inicia o bloco de código que pode gerar erros.
    try:

        # Armazena o comando SQL responsável por inserir uma tarefa.
        # INSERT INTO indica que será realizado um cadastro.
        # tarefa é o nome da tabela que receberá os dados.
        # Os campos entre parênteses representam as colunas.
        # VALUES indica os valores que serão inseridos.
        # %s são marcadores que serão substituídos pelos parâmetros.
        sql = """
        INSERT INTO tarefa
        (nomeTarefa, descricao, categoria, dataPrazo, prioridade)
        VALUES (%s, %s, %s, %s, %s)
        """

        # EXECUTE executa o comando SQL armazenado na variável sql.
        # A tupla fornece os valores que substituirão os marcadores %s.
        # Cada valor corresponde à sua respectiva coluna.
        #
        # A utilização de parâmetros separados do comando SQL
        # ajuda a prevenir ataques de SQL Injection.
        cursor.execute(
            sql,
            (nome_tarefa, descricao, categoria, data_prazo, prioridade)
        )

        # COMMIT confirma as alterações realizadas no banco.
        # Sem essa confirmação, a inserção pode não ser efetivada.
        conexao.commit()

        # Retorna True para informar que o cadastro foi realizado.
        return True

    # Se acontecer algum erro durante a inserção,
    # o EXCEPT será executado.
    except Error as erro:

        # Exibe no terminal a mensagem do erro ocorrido.
        print(f"ERRO! Falha ao inserir a tarefa: {erro}")

        # Retorna False para informar que o cadastro falhou.
        return False

    # FINALLY é executado independentemente de a operação
    # ter funcionado ou apresentado um erro.
    finally:

        # CLOSE encerra o cursor.
        cursor.close()

        # CLOSE encerra a conexão com o banco de dados.
        conexao.close()


# =============================================================
# 4. FUNÇÃO PARA CONSULTAR TODAS AS TAREFAS
# =============================================================

# Define a função responsável por buscar todas as tarefas
# que estão cadastradas na tabela tarefa.
def consultar_tarefas():

    # Chama a função conectar() para estabelecer a conexão.
    conexao, cursor = conectar()

    # Verifica se a conexão com o banco de dados falhou.
    if conexao is None:

        # Retorna uma lista vazia caso não consiga conectar.
        # Isso evita que a aplicação tente consultar sem conexão.
        return []

    # TRY inicia a tentativa de executar a consulta SQL.
    try:

        # SELECT é utilizado para consultar informações.
        # O comando seleciona as colunas desejadas da tabela tarefa.
        sql = """

              SELECT

                # IDTAREFA será o nome utilizado para acessar
                # o identificador da tarefa no Python.
                idTarefa AS idtarefa,

                # DATA_PRAZO será o nome utilizado no Python
                # para acessar a coluna dataPrazo.
                dataPrazo AS data_prazo,

                # NOME_TAREFA será o nome utilizado no Python
                # para acessar a coluna nomeTarefa.
                nomeTarefa AS nome_tarefa,

                # Seleciona o status da tarefa.
                status,

                # Seleciona a descrição da tarefa.
                descricao,

                # Seleciona a categoria.
                categoria,

                # Seleciona a prioridade.
                prioridade

              # FROM indica de qual tabela os dados serão consultados.
              FROM tarefa

              """

        # EXECUTE executa o comando SELECT armazenado na variável sql.
        cursor.execute(sql)

        # FETCHALL recupera todas as linhas retornadas pela consulta.
        # Como o cursor foi criado com dictionary=True,
        # os resultados serão organizados em uma lista de dicionários.
        tarefas = cursor.fetchall()

        # Retorna todas as tarefas encontradas para o app.py.
        return tarefas

    # Se ocorrer algum erro durante a consulta, executa o EXCEPT.
    except Error as erro:

        # Exibe a mensagem de erro no terminal.
        print(f"ERRO! Falha ao listar as tarefas: {erro}")

        # Retorna uma lista vazia caso a consulta falhe.
        return []

    # FINALLY sempre será executado ao terminar a operação.
    finally:

        # Encerra o cursor utilizado na consulta.
        cursor.close()

        # Encerra a conexão com o banco de dados.
        conexao.close()


# =============================================================
# 5. FUNÇÃO PARA CONCLUIR UMA TAREFA
# =============================================================

# Define a função que altera o status de uma tarefa
# para "Concluída".
# Recebe como parâmetro o ID da tarefa que será alterada.
def concluir_tarefa(idtarefa):

    # Estabelece a conexão com o banco e cria o cursor.
    conexao, cursor = conectar()

    # Verifica se a conexão foi estabelecida.
    if conexao is None:

        # Se não houver conexão, retorna False.
        return False

    # Inicia a tentativa de executar a alteração.
    try:

        # UPDATE indica que será realizada uma atualização.
        # SET define qual informação será modificada.
        # Neste caso, o status recebe o valor "Concluída".
        # WHERE identifica qual tarefa será alterada.
        # O ID garante que somente a tarefa correspondente
        # seja selecionada para a atualização.
        sql = """
        UPDATE tarefa
        SET status = 'Concluída'
        WHERE idTarefa = %s
        """

        # Executa o UPDATE.
        # A tupla (idtarefa,) fornece o ID para substituir o %s.
        #
        # A vírgula é importante porque cria uma tupla
        # com apenas um elemento.
        cursor.execute(sql, (idtarefa,))

        # COMMIT confirma a alteração do status no banco.
        conexao.commit()

        # Retorna True para informar que a operação foi executada.
        return True

    # Captura possíveis erros do MySQL.
    except Error as erro:

        # Exibe o erro no terminal.
        print(f"ERRO! Falha ao concluir a tarefa: {erro}")

        # Retorna False caso a operação falhe.
        return False

    # Executa independentemente do resultado.
    finally:

        # Encerra o cursor.
        cursor.close()

        # Encerra a conexão.
        conexao.close()


# =============================================================
# 6. FUNÇÃO PARA EDITAR UMA TAREFA
# =============================================================

# Define a função responsável por modificar as informações
# de uma tarefa que já está cadastrada.
#
# Recebe o ID da tarefa e os cinco dados atualizados.
def alterar_tarefa(
    idtarefa,
    nome_tarefa,
    descricao,
    categoria,
    data_prazo,
    prioridade
):

    # Estabelece a conexão com o banco de dados.
    conexao, cursor = conectar()

    # Verifica se a conexão foi estabelecida.
    if conexao is None:

        # Retorna False se não conseguir conectar.
        return False

    # Inicia a tentativa de executar o comando SQL.
    try:

        # UPDATE indica que será realizada uma atualização.
        # SET define as colunas que receberão novos valores.
        # Cada coluna possui um marcador %s.
        # WHERE identifica qual tarefa será modificada pelo ID.
        sql = """
        UPDATE tarefa
        SET
        nomeTarefa = %s,
        descricao = %s,
        categoria = %s,
        dataPrazo = %s,
        prioridade = %s
        WHERE idTarefa = %s
        """

        # Executa o comando SQL.
        # A tupla fornece os valores na mesma ordem
        # em que os marcadores %s aparecem no comando.
        #
        # O ID é enviado por último porque seu marcador
        # aparece na condição WHERE.
        cursor.execute(
            sql,
            (
                nome_tarefa,
                descricao,
                categoria,
                data_prazo,
                prioridade,
                idtarefa
            )
        )

        # Confirma as alterações realizadas no banco de dados.
        conexao.commit()

        # Retorna True para indicar que a operação foi executada.
        return True

    # Captura possíveis erros durante a edição.
    except Error as erro:

        # Exibe a mensagem de erro no terminal.
        print(f"ERRO! Falha ao editar a tarefa: {erro}")

        # Retorna False se a operação falhar.
        return False

    # Executa sempre, independentemente do resultado.
    finally:

        # Fecha o cursor.
        cursor.close()

        # Fecha a conexão com o banco.
        conexao.close()


# =============================================================
# 7. FUNÇÃO PARA APAGAR UMA TAREFA
# =============================================================

# Define a função responsável por excluir uma tarefa do banco.
# Recebe o ID da tarefa que deverá ser removida.
def apagar_tarefa(idtarefa):

    # Estabelece a conexão com o banco de dados.
    conexao, cursor = conectar()

    # Verifica se a conexão foi estabelecida.
    if conexao is None:

        # Se não houver conexão, retorna False.
        return False

    # Inicia a tentativa de executar a exclusão.
    try:

        # DELETE FROM indica que será realizada uma exclusão.
        # tarefa é a tabela onde está o registro.
        # WHERE identifica qual registro será removido.
        # O ID impede que todas as tarefas sejam excluídas.
        sql = """
        DELETE FROM tarefa
        WHERE idTarefa = %s
        """

        # Executa o comando DELETE.
        # A tupla fornece o ID que substituirá o marcador %s.
        cursor.execute(sql, (idtarefa,))

        # COMMIT confirma a exclusão no banco de dados.
        conexao.commit()

        # Retorna True para informar que a operação foi executada.
        return True

    # Captura possíveis erros durante a exclusão.
    except Error as erro:

        # Exibe o erro no terminal.
        print(f"ERRO! Falha ao excluír a tarefa: {erro}")

        # Retorna False caso a operação falhe.
        return False

    # Executa sempre, independentemente do resultado.
    finally:

        # Encerra o cursor.
        cursor.close()

        # Encerra a conexão.
        conexao.close()


# =============================================================
# 8. FUNÇÃO PARA BUSCAR UMA TAREFA ESPECÍFICA
# =============================================================

# Define a função que procura uma tarefa específica pelo ID.
# É utilizada quando precisamos recuperar os dados de uma tarefa.
def buscar_tarefa(idtarefa):

    # Estabelece a conexão com o banco de dados.
    conexao, cursor = conectar()

    # Verifica se a conexão falhou.
    if conexao is None:

        # Retorna None porque não foi possível realizar a busca.
        return None

    # Inicia a tentativa de executar a consulta.
    try:

        # SELECT consulta as informações da tarefa.
        # Os campos recebem apelidos (AS) para facilitar
        # o acesso aos dados no Python e nos templates HTML.
        #
        # FROM tarefa indica a tabela consultada.
        # WHERE idTarefa = %s procura somente a tarefa
        # que possui o identificador recebido pela função.
        sql = """
              SELECT
                  idTarefa AS idtarefa,
                  dataPrazo AS data_prazo,
                  nomeTarefa AS nome_tarefa,
                  status,
                  descricao,
                  categoria,
                  prioridade
              FROM tarefa
              WHERE idTarefa = %s
              """

        # Executa a consulta.
        # A tupla fornece o ID que substituirá o marcador %s.
        cursor.execute(sql, (idtarefa,))

        # FETCHONE recupera somente o primeiro registro encontrado.
        # Como o cursor utiliza dictionary=True, retorna um dicionário.
        #
        # Se encontrar a tarefa, devolve seus dados.
        # Se não encontrar, retorna None.
        return cursor.fetchone()

    # Captura possíveis erros durante a busca.
    except Error as erro:

        # Exibe a mensagem de erro no terminal.
        print(f"ERRO! Falha ao buscar a tarefa: {erro}")

        # Retorna None caso a consulta apresente algum problema.
        return None

    # Executa sempre, independentemente do resultado.
    finally:

        # Encerra o cursor.
        cursor.close()

        # Encerra a conexão com o banco de dados.
        conexao.close()
