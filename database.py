import os

import psycopg
from psycopg import Error
from psycopg.rows import dict_row


def conectar():
    try:
        conexao = psycopg.connect(
            os.environ["DATABASE_URL"],
            row_factory=dict_row,
            prepare_threshold=None,
            connect_timeout=10,
)

        cursor = conexao.cursor()

        return conexao, cursor

    except Error as erro:
        print(f"ERRO! Falha ao se conectar com o banco de dados: {erro}")
        return None, None

#-----------------------------------------------------------------------------------------
def inserir_tarefa(nome_tarefa, descricao, categoria, data_prazo, prioridade):
    conexao, cursor = conectar()

    if conexao is None:
        return False

    try:
        sql = """
        INSERT INTO tarefa
        (nomeTarefa, descricao, categoria, dataPrazo, prioridade)
        VALUES (%s, %s, %s, %s, %s)
        """

        cursor.execute(
            sql,
            (nome_tarefa, descricao, categoria, data_prazo, prioridade)
        )

        conexao.commit()

        return True

    except Error as erro:
        print(f"ERRO! Falha ao inserir a tarefa: {erro}")
        return False

    finally:
        cursor.close()
        conexao.close()

#-----------------------------------------------------------------------------------------
def consultar_tarefas():
    conexao, cursor = conectar()

    if conexao is None:
        return []

    try:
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
        """

        cursor.execute(sql)

        tarefas = cursor.fetchall()

        return tarefas

    except Error as erro:
        print(f"ERRO! Falha ao listar as tarefas: {erro}")
        return []

    finally:
        cursor.close()
        conexao.close()

#-----------------------------------------------------------------------------------------
def concluir_tarefa(idtarefa):
    conexao, cursor = conectar()

    if conexao is None:
        return False

    try:
        sql = """
        UPDATE tarefa
        SET status = 'Concluída'
        WHERE idTarefa = %s
        """

        cursor.execute(sql, (idtarefa,))

        conexao.commit()

        return True

    except Error as erro:
        print(f"ERRO! Falha ao concluir a tarefa: {erro}")
        return False

    finally:
        cursor.close()
        conexao.close()

#-----------------------------------------------------------------------------------------
def alterar_tarefa(
    idtarefa,
    nome_tarefa,
    descricao,
    categoria,
    data_prazo,
    prioridade
):
    conexao, cursor = conectar()

    if conexao is None:
        return False

    try:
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

        conexao.commit()

        return True

    except Error as erro:
        print(f"ERRO! Falha ao editar a tarefa: {erro}")
        return False

    finally:
        cursor.close()
        conexao.close()

#-----------------------------------------------------------------------------------------
def apagar_tarefa(idtarefa):
    conexao, cursor = conectar()

    if conexao is None:
        return False

    try:
        sql = """
        DELETE FROM tarefa
        WHERE idTarefa = %s
        """

        cursor.execute(sql, (idtarefa,))

        conexao.commit()

        return True

    except Error as erro:
        print(f"ERRO! Falha ao excluír a tarefa: {erro}")
        return False

    finally:
        cursor.close()
        conexao.close()

#-----------------------------------------------------------------------------------------
def buscar_tarefa(idtarefa):
    conexao, cursor = conectar()

    if conexao is None:
        return None

    try:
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
        cursor.execute(sql, (idtarefa,))
        return cursor.fetchone()

    except Error as erro:
        print(f"ERRO! Falha ao buscar a tarefa: {erro}")
        return None

    finally:
        cursor.close()
        conexao.close()
#-----------------------------------------------------------------------------------------
def reabrir_tarefa(idtarefa):
    conexao, cursor = conectar()

    if conexao is None:
        return False

    try:
        sql = """
        UPDATE tarefa
        SET status = 'Pendente'
        WHERE idTarefa = %s
        """
        cursor.execute(sql, (idtarefa,))
        conexao.commit()
        return True
    except Error as erro:
        print(f"ERRO! Falha ao reabrir a tarefa: {erro}")
        return False
    finally:
        cursor.close()
        conexao.close()

