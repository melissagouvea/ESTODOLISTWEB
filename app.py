
from datetime import date
from flask import Flask, render_template, request, session, redirect, flash
from database import (
    consultar_tarefas,
    inserir_tarefa,
    buscar_tarefa,
    concluir_tarefa,
    alterar_tarefa,
    apagar_tarefa
)



app = Flask(__name__)
app.secret_key = "senai"
ADM_EMAIL = "123@gmail.com"
ADM_SENHA = "123"
CATEGORIAS = [
    "Escola",
    "Trabalho",
    "Projetos",
    "Pessoal",
    "Saúde",
    "Outros"
]


# 3. FUNÇÃO DE VALIDAÇÃO DAS TAREFAS
def validar_tarefa(nome, descricao, categoria, prazo, prioridade,prazo_atual=None):
    erros = []
    if len(nome) < 5 or len(nome) > 30 or nome.isdigit():
        erros.append("Nome: de 5 a 30 caracteres, não só números.")

    # Verifica se a descrição ultrapassa o limite de 100 caracteres.
    if len(descricao) > 100:

        # Se ultrapassar, adiciona uma mensagem à lista de erros.
        erros.append("Descrição: no máximo 100 caracteres.")

    # Verifica se a categoria possui menos de 5 caracteres,
    # mais de 30 caracteres ou se contém somente números.
    if len(categoria) < 5 or len(categoria) > 30 or categoria.isdigit():

        # Adiciona a mensagem correspondente à lista de erros.
        erros.append("Categoria: de 5 a 30 caracteres, não só números.")

    # Verifica se a prioridade está entre as três opções permitidas.
    # NOT IN significa que o valor NÃO pertence à sequência informada.
    if prioridade not in ("ALTA", "MEDIA", "BAIXA"):

        # Se a prioridade não for válida, registra o erro.
        erros.append("Prioridade inválida.")

    # TRY indica que o Python tentará executar um código
    # que pode gerar algum erro durante a execução.
    try:

        # FROMISOFORMAT transforma o texto recebido em uma data.
        # O formato esperado é AAAA-MM-DD.
        data = date.fromisoformat(prazo)

        # TODAY() retorna a data atual.
        # Compara a data informada com a data de hoje.
        # Se o prazo for anterior ao dia atual, será inválido.
        if data < date.today() and prazo != prazo_atual:

            # Adiciona o erro à lista.
            erros.append("Prazo: a data não pode ser no passado")

    # EXCEPT captura um erro específico.
    # VALUEERROR acontece quando o texto não pode ser convertido
    # em uma data válida pelo fromisoformat().
    except ValueError:

        # Informa que o usuário precisa fornecer uma data válida.
        erros.append("Prazo: informe uma data válida")

    # RETURN devolve o resultado da função.
    # Se a lista estiver vazia, significa que não foram encontrados erros.
    # Se possuir mensagens, significa que existem dados inválidos.
    return erros


# =============================================================
# 4. ROTA DA PÁGINA INICIAL
# =============================================================

# ROUTE define o endereço que será acessado no navegador.
# "/" representa a página inicial do sistema.
@app.route("/")
def index():

    # Verifica se a chave "login" NÃO está presente na sessão.
    # Isso significa que o usuário ainda não realizou o login.
    if "login" not in session:

        # REDIRECT redireciona o usuário para a página de login.
        return redirect("/login")

    # Chama a função consultar_tarefas(), que está no arquivo database.py.
    # O resultado da consulta é armazenado na variável tarefas.
    tarefas = consultar_tarefas()

    # RENDER_TEMPLATE carrega o arquivo index.html.
    # Também envia a variável tarefas para o HTML.
    # Assim, a página consegue exibir as tarefas consultadas.
    return render_template("index.html", tarefas=tarefas)


# =============================================================
# 5. ROTA DE LOGIN
# =============================================================

# Define a rota "/login".
# METHODS permite dois tipos de requisição:
# GET: acessar e visualizar a página.
# POST: enviar os dados preenchidos no formulário.
@app.route("/login", methods=["GET", "POST"])
def login():

    # Verifica se a chave "login" já existe na sessão.
    # Se existir, significa que o usuário já está autenticado.
    if "login" in session:

        # Redireciona o usuário para a página inicial.
        return redirect("/")

    # REQUEST.METHOD identifica o tipo de requisição recebida.
    # Aqui verificamos se o usuário está apenas acessando a página.
    if request.method == "GET":

        # Exibe o arquivo login.html.
        return render_template("login.html")

    # Se a requisição não for GET, será tratada como POST.
    # REQUEST.FORM acessa os dados enviados pelo formulário.

    # GET("email") recupera o conteúdo do campo chamado email.
    email = request.form.get("email")

    # Recupera o conteúdo do campo chamado senha.
    senha = request.form.get("senha")

    # Compara o e-mail e a senha digitados com as credenciais
    # definidas nas variáveis ADM_EMAIL e ADM_SENHA.
    if email == ADM_EMAIL and senha == ADM_SENHA:

        # SESSION armazena informações durante a navegação.
        # Cria a chave "login" e atribui o valor True.
        # Isso indica que o usuário está autenticado.
        session["login"] = True

        # Após o login correto, redireciona para a página inicial.
        return redirect("/")

    # ELSE executa quando a condição do IF é falsa.
    else:

        # Se o e-mail ou a senha estiverem incorretos,
        # exibe novamente o formulário de login.
        # MSGERRO envia uma mensagem para o arquivo login.html.
        return render_template(
            "login.html",
            msgerro="ERRO: Email OU Senha INCORRETOS!"
        )


# =============================================================
# 6. ROTA DE LOGOUT
# =============================================================

# Define a rota responsável por encerrar a sessão do usuário.
@app.route("/logout")
def logout():

    # SESSION.CLEAR() remove todas as informações armazenadas
    # na sessão atual, encerrando o login.
    session.clear()
    flash("Você saiu do sistema.")
     # Depois de sair da conta, redireciona para a página de login.
    return redirect("/login")

   
    


# =============================================================
# 7. TRATAMENTO DE ERRO 404
# =============================================================

# ERRORHANDLER identifica um erro específico do Flask.
# O número 404 representa uma página não encontrada.
@app.errorhandler(404)
def not_found(erro):

    # Quando uma página não existe, o sistema exibe
    # um arquivo HTML personalizado chamado erro404.html.
    return render_template("erro404.html")


# =============================================================
# 8. ROTA PARA ADICIONAR TAREFAS
# =============================================================

# Define a rota "/adicionar".
# GET: abre o formulário de cadastro.
# POST: recebe os dados preenchidos pelo usuário.
@app.route("/adicionar", methods=["GET", "POST"])
def adicionar():

    # Verifica se o usuário está acessando a página pela primeira vez.
    if request.method == "GET":

        # Exibe o formulário formulario.html.
        return render_template(

            # Nome do arquivo HTML que será carregado.
            "formulario.html",

            # Envia a lista de categorias para o HTML.
            categorias=CATEGORIAS,

            # Envia um dicionário vazio, pois ainda não existem
            # informações preenchidas para uma nova tarefa.
            dados={},

            # Envia uma lista vazia porque ainda não existem erros.
            erros=[]
        )

    # ---------------------------------------------------------
    # 8.1 RECEBENDO OS DADOS DO FORMULÁRIO
    # ---------------------------------------------------------

    # REQUEST.FORM.GET recupera o valor enviado pelo formulário.
    # O primeiro argumento é o nome do campo HTML.
    # O segundo argumento é o valor padrão, caso o campo não exista.
    # STRIP() remove os espaços em branco do início e do final do texto.
    nome_tarefa = request.form.get("nome_tarefa", "").strip()

    # Recupera a descrição da tarefa e remove espaços das extremidades.
    descricao = request.form.get("descricao", "").strip()

    # Recupera a categoria selecionada e remove espaços das extremidades.
    categoria = request.form.get("categoria", "").strip()

    # Recupera a data de prazo informada no formulário.
    data_prazo = request.form.get("data_prazo", "")

    # Recupera a prioridade selecionada pelo usuário.
    prioridade = request.form.get("prioridade", "")

    # ---------------------------------------------------------
    # 8.2 VALIDANDO OS DADOS RECEBIDOS
    # ---------------------------------------------------------

    # Chama a função validar_tarefa(), criada anteriormente.
    # Envia os cinco dados recebidos do formulário como argumentos.
    # A função verifica se existem informações inválidas.
    # O resultado é armazenado na variável erros.
    erros = validar_tarefa(
        nome_tarefa,
        descricao,
        categoria,
        data_prazo,
        prioridade
    )

    # Verifica se a lista erros contém alguma mensagem.
    # Uma lista vazia é considerada FALSA.
    # Uma lista com pelo menos um elemento é considerada VERDADEIRA.
    if erros:

        # Se houver erros, o sistema não prossegue para o cadastro.
        # Em vez disso, exibe novamente o formulário.
        return render_template(

            # Carrega novamente o formulário.
            "formulario.html",

            # Envia novamente as categorias disponíveis.
            categorias=CATEGORIAS,

            # REQUEST.FORM contém os dados enviados pelo usuário.
            # Assim, os campos podem continuar preenchidos,
            # evitando que ele precise digitar tudo novamente.
            dados=request.form,

            # Envia a lista de mensagens de erro para o HTML.
            erros=erros
        )

    # ---------------------------------------------------------
    # 8.3 SALVANDO A TAREFA NO BANCO DE DADOS
    # ---------------------------------------------------------

    # Chama a função inserir_tarefa(), que está no database.py.
    # Envia os cinco dados da tarefa para serem armazenados.
    # O IF verifica o resultado retornado pela função.
    if inserir_tarefa(
        nome_tarefa,
        descricao,
        categoria,
        data_prazo,
        prioridade
    ):

        # Se a inserção funcionar, cria uma mensagem temporária
        # informando que a tarefa foi adicionada com sucesso.
        flash("Tarefa adicionada com sucesso!")

    # ELSE acontece quando a inserção não é bem-sucedida.
    else:

        # Cria uma mensagem temporária informando que ocorreu um erro.
        flash("Não foi possível salvar. Confira a conexão com o banco.")

    # Depois da tentativa de cadastro, redireciona para a página inicial.
    # Nela, as tarefas poderão ser consultadas novamente.
    return redirect("/")


# =============================================================
# 9. ROTA PARA CONCLUIR UMA TAREFA
# =============================================================

# Define uma rota dinâmica.
# <int:idtarefa> significa que a URL receberá um número inteiro.
# Esse número representa o ID da tarefa que será concluída.
# METHODS=["POST"] permite que essa ação seja executada por POST.
@app.route("/concluir/<int:idtarefa>", methods=["POST"])
def concluir(idtarefa):

    # Procura no banco de dados a tarefa que possui o ID recebido.
    # O resultado fica armazenado na variável tarefa.
    tarefa = buscar_tarefa(idtarefa)

    # Verifica duas situações:
    # 1. Se a tarefa não foi encontrada (None).
    # 2. Se ela já está com o status "Concluída".
    if tarefa is None or tarefa["status"] == "Concluída":

        # Informa que não existe uma tarefa disponível para concluir.
        flash("Não há o que concluir nessa tarefa.")

    # ELIF significa "senão, se".
    # Se a primeira condição for falsa, tenta concluir a tarefa.
    # CONCLUIR_TAREFA recebe o ID e altera o status no banco.
    elif concluir_tarefa(idtarefa):

        # Se a alteração funcionar, exibe uma mensagem de sucesso.
        flash("Tarefa concluída. Bom trabalho!")

    # ELSE acontece se a tarefa foi encontrada e ainda não estava
    # concluída, mas a operação de conclusão falhou.
    else:

        # Informa que não foi possível concluir a tarefa.
        flash("Não foi possível concluír a tarefa.")

    # Independentemente do resultado, volta para a página inicial.
    return redirect("/")

#--------------------------------------------------------------------------------------------
# 10. ROTA PARA EXCLUIR UMA TAREFA
@app.route("/excluir/<int:idtarefa>", methods=["GET", "POST"])
def excluir(idtarefa):
    tarefa = buscar_tarefa(idtarefa)
    if tarefa is None:
        flash("Tarefa não encontrada.")
        return redirect("/")
    if request.method == "GET":
        return render_template(
            "confirmar_exclusao.html",
            tarefa=tarefa
        )
    apagar_tarefa(idtarefa)
    flash("Tarefa excluída.")
    return redirect("/")
#-------------------------------------------------------------------------------------------
@app.route("/editar/<int:idtarefa>", methods=["GET", "POST"])
def editar(idtarefa):
    tarefa = buscar_tarefa(idtarefa)
    if tarefa is None:
        flash("Tarefa não encontrada.")
        return redirect("/")
    if request.method == "GET":
        return render_template("formulario.html", categorias=CATEGORIAS,
                               dados=tarefa, erros=[])
    nome_tarefa = request.form.get("nome_tarefa", "").strip()
    nome_tarefa = nome_tarefa or tarefa["nome_tarefa"]
    descricao = request.form.get("descricao", "").strip()
    categoria = request.form.get("categoria", "").strip()
    prazo_atual = tarefa["data_prazo"].isoformat()
    data_prazo = request.form.get("data_prazo", "") or prazo_atual
    prioridade = request.form.get("prioridade", "")
    erros = validar_tarefa(nome_tarefa, descricao, categoria,
                           data_prazo, prioridade, prazo_atual)
    if erros:
        return render_template("formulario.html", categorias=CATEGORIAS,
                                dados=request.form, erros=erros)
    if alterar_tarefa(idtarefa, nome_tarefa, descricao, categoria,
                      data_prazo, prioridade):
        flash("Tarefa atualizada.")
    else:
        flash("Não foi possível atualizar a tarefa.")
#--------------------------------------------------------------------------------------------------------------------------
# 11. EXECUÇÃO DA APLICAÇÃO
if __name__ == "__main__":
    app.run(debug=True, port=5000)
