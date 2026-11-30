
# =============================================================
# 1. IMPORTAÇÕES
# =============================================================

# Importa date, utilizada para trabalhar com datas.
# Permite comparar datas e verificar se um prazo está no passado.
from datetime import date

# Importa recursos do Flask:
# Flask: cria a aplicação.
# render_template: carrega e exibe arquivos HTML.
# request: recebe informações enviadas pelo usuário.
# session: armazena informações da sessão, como o login.
# redirect: redireciona o usuário para outra página.
# flash: cria mensagens temporárias de sucesso ou erro.
from flask import Flask, render_template, request, session, redirect, flash

# Importa funções do arquivo database.py.
# Essas funções são responsáveis por conversar com o banco de dados.
# consultar_tarefas: consulta todas as tarefas.
# inserir_tarefa: cadastra uma nova tarefa.
# buscar_tarefa: procura uma tarefa pelo seu ID.
# concluir_tarefa: altera o status de uma tarefa.
# apagar_tarefa: exclui uma tarefa.
from database import (
    consultar_tarefas,
    inserir_tarefa,
    buscar_tarefa,
    concluir_tarefa,
    alterar_tarefa,
    apagar_tarefa
)


# =============================================================
# 2. CONFIGURAÇÕES INICIAIS
# =============================================================

# Cria a aplicação Flask.
# __name__ identifica o módulo atual e ajuda o Flask
# a localizar arquivos e recursos da aplicação.
app = Flask(__name__)

# Define uma chave secreta utilizada pelo Flask para proteger
# os dados da sessão e permitir o funcionamento do flash.
app.secret_key = "senai"

# Define as credenciais utilizadas pelo administrador.
# São as informações que serão comparadas no momento do login.
ADM_EMAIL = "123@gmail.com"
ADM_SENHA = "123"

# Cria uma lista com todas as categorias disponíveis.
# Essa lista será utilizada no formulário de cadastro e edição.
CATEGORIAS = [
    "Escola",
    "Trabalho",
    "Projetos",
    "Pessoal",
    "Saúde",
    "Outros"
]


# =============================================================
# 3. FUNÇÃO DE VALIDAÇÃO DAS TAREFAS
# =============================================================

# Define uma função que recebe os cinco dados de uma tarefa.
# Sua responsabilidade é verificar se as informações estão corretas.
def validar_tarefa(nome, descricao, categoria, prazo, prioridade,prazo_atual=None):

    # Cria uma lista vazia.
    # Nela serão armazenadas todas as mensagens de erro encontradas.
    erros = []

    # LEN() conta a quantidade de caracteres.
    # ISDIGIT() verifica se o conteúdo é formado somente por números.
    # Se o nome tiver menos de 5 caracteres, mais de 30
    # ou for composto somente por números, será considerado inválido.
    if len(nome) < 5 or len(nome) > 30 or nome.isdigit():

        # APPEND() adiciona uma mensagem ao final da lista de erros.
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


# =============================================================
# 10. ROTA PARA EXCLUIR UMA TAREFA
# =============================================================

# Define uma rota dinâmica para excluir uma tarefa.
# <int:idtarefa> recebe o ID da tarefa pela URL.
# GET: exibe a tela de confirmação.
# POST: executa a exclusão da tarefa.
@app.route("/excluir/<int:idtarefa>", methods=["GET", "POST"])
def excluir(idtarefa):

    # Busca no banco de dados a tarefa correspondente ao ID recebido.
    tarefa = buscar_tarefa(idtarefa)

    # Verifica se a tarefa não foi encontrada.
    if tarefa is None:

        # Exibe uma mensagem informando que a tarefa não existe.
        flash("Tarefa não encontrada.")

        # Redireciona para a página inicial.
        return redirect("/")

    # Verifica se a requisição é GET.
    # Nesse momento, o sistema ainda não exclui a tarefa.
    if request.method == "GET":

        # Exibe a página de confirmação de exclusão.
        # Também envia os dados da tarefa para o HTML,
        # permitindo que o usuário confira qual tarefa será excluída.
        return render_template(
            "confirmar_exclusao.html",
            tarefa=tarefa
        )

    # Se não for GET, será POST.
    # Chama a função apagar_tarefa() do database.py.
    # Envia o ID da tarefa que deverá ser removida do banco.
    apagar_tarefa(idtarefa)

    # Cria uma mensagem temporária informando que a tarefa foi excluída.
    flash("Tarefa excluída.")

    # Depois da exclusão, retorna para a página inicial.
    return redirect("/")
#-------------------------------------------------------------------------------------------

# Cria uma rota para editar uma tarefa específica.
# <int:idtarefa> indica que a rota receberá um número inteiro como identificador.
# Esse número corresponde ao ID da tarefa que será editada.
# methods=["GET", "POST"] permite que essa rota trabalhe com dois métodos:
# GET para abrir o formulário e POST para enviar as alterações.

@app.route("/editar/<int:idtarefa>", methods=["GET", "POST"])


# Define a função editar e recebe o ID da tarefa pela URL.
# O valor recebido em idtarefa será utilizado para localizar a tarefa no banco.

def editar(idtarefa):

    # Chama a função buscar_tarefa(), que está no arquivo database.py.
    # Ela pesquisa no banco de dados uma tarefa que tenha o ID informado.
    # O resultado encontrado é armazenado na variável tarefa.

    tarefa = buscar_tarefa(idtarefa)


    # Verifica se a função buscar_tarefa() não encontrou nenhuma tarefa.
    # Quando não encontra, ela retorna None.

    if tarefa is None:

        # Cria uma mensagem temporária informando que a tarefa não foi encontrada.
        # Essa mensagem poderá ser exibida pelo arquivo _mensagens.html.

        flash("Tarefa não encontrada.")

        # Redireciona o usuário para a página inicial do sistema.
        # O "/" representa a rota principal do EsToDoList.

        return redirect("/")


    # Verifica se a requisição recebida utiliza o método GET.
    # GET acontece quando o usuário acessa a página de edição,
    # antes de enviar qualquer alteração.

    if request.method == "GET":

        # Carrega o arquivo formulario.html para mostrar os campos de edição.
        # categorias=CATEGORIAS envia a lista de categorias disponíveis.
        # dados=tarefa envia as informações atuais da tarefa encontrada.
        # erros=[] envia uma lista vazia, pois ainda não existem erros de validação.
        #
        # Assim, o formulário pode aparecer preenchido com os dados atuais da tarefa.

        return render_template("formulario.html", categorias=CATEGORIAS,
                               dados=tarefa, erros=[])


    # A partir daqui, o código trata o envio do formulário pelo método POST.
    # Ou seja, o usuário já preencheu ou alterou os campos e clicou em salvar.


    # Recupera o nome da tarefa enviado pelo formulário.
    # request.form.get() busca o valor do campo que possui name="nome_tarefa".
    # O "" define um valor padrão vazio caso o campo não seja encontrado.
    # strip() remove espaços em branco do começo e do final do texto.

    nome_tarefa = request.form.get("nome_tarefa", "").strip()


    # Verifica se o usuário deixou o campo do nome vazio.
    # Se estiver vazio, mantém o nome que já estava cadastrado na tarefa.
    # Se tiver um novo nome, utiliza o valor digitado pelo usuário.
    #
    # O operador or retorna o primeiro valor verdadeiro.
    # Portanto, se nome_tarefa estiver vazio, será utilizado o nome anterior.

    nome_tarefa = nome_tarefa or tarefa["nome_tarefa"]


    # Recupera a descrição enviada pelo formulário.
    # O strip() remove espaços em branco do início e do final.
    # Se o campo não existir, utiliza uma string vazia.

    descricao = request.form.get("descricao", "").strip()


    # Recupera a categoria selecionada pelo usuário.
    # O strip() remove espaços desnecessários do início e do final.

    categoria = request.form.get("categoria", "").strip()


    # Recupera a data de prazo que já estava cadastrada na tarefa.
    # tarefa["data_prazo"] acessa o valor da data no dicionário da tarefa.
    # isoformat() transforma a data em uma string no formato AAAA-MM-DD.
    # Esse formato é utilizado pelo campo de data do HTML.

    prazo_atual = tarefa["data_prazo"].isoformat()


    # Recupera a nova data enviada pelo formulário.
    # Se o usuário não informar uma nova data, mantém o prazo anterior.
    # O operador or faz essa escolha entre a nova data e a data atual.

    data_prazo = request.form.get("data_prazo", "") or prazo_atual


    # Recupera a prioridade selecionada no formulário.
    # O valor pode ser ALTA, MEDIA ou BAIXA, conforme as opções do sistema.

    prioridade = request.form.get("prioridade", "")


    # Chama a função validar_tarefa() para verificar se os dados preenchidos
    # pelo usuário estão corretos.
    #
    # São enviados:
    # nome_tarefa: nome da tarefa.
    # descricao: descrição.
    # categoria: categoria selecionada.
    # data_prazo: nova data de prazo.
    # prioridade: prioridade selecionada.
    # prazo_atual: data que já estava cadastrada.
    #
    # Os erros encontrados são armazenados na variável erros.

    erros = validar_tarefa(nome_tarefa, descricao, categoria,
                           data_prazo, prioridade, prazo_atual)


    # Verifica se a lista erros contém algum problema.
    # Se houver erros, a condição será verdadeira.

    if erros:

        # Carrega novamente o formulário de edição.
        # categorias=CATEGORIAS envia as categorias disponíveis.
        # dados=request.form mantém os valores que o usuário digitou.
        # erros=erros envia a lista de problemas encontrados.
        #
        # Dessa forma, o usuário consegue visualizar os erros e corrigir
        # os campos sem precisar preencher tudo novamente.

        return render_template("formulario.html", categorias=CATEGORIAS,
                                dados=request.form, erros=erros)


    # Se não houver erros, chama a função alterar_tarefa() do database.py.
    # Ela recebe o ID da tarefa e os novos valores.
    # A função executa um UPDATE no banco de dados para salvar as alterações.
    #
    # Se a operação funcionar, retorna True.
    # Se ocorrer algum problema, retorna False.

    if alterar_tarefa(idtarefa, nome_tarefa, descricao, categoria,
                      data_prazo, prioridade):

        # Se a alteração for realizada com sucesso,
        # cria uma mensagem temporária de confirmação.

        flash("Tarefa atualizada.")

    else:

        # Se a função retornar False, informa que não foi possível
        # realizar a atualização no banco de dados.

        flash("Não foi possível atualizar a tarefa.")


    # Depois de tentar salvar a alteração, redireciona o usuário
    # para a página inicial do sistema.
    # Nela, a lista de tarefas será carregada novamente.

    return redirect("/")

#-----------------------------------------------------------------------

@app.route("/logout")
def logout():
    session.clear()
    flash("Você saiu do sistema.")
    return redirect("/login")




# =============================================================
# 11. EXECUÇÃO DA APLICAÇÃO
# =============================================================

# __name__ == "__main__" verifica se este arquivo está sendo
# executado diretamente, e não apenas importado por outro arquivo.
if __name__ == "__main__":

    # APP.RUN inicia o servidor de desenvolvimento do Flask.
    # DEBUG=True ativa o modo de depuração, facilitando encontrar erros.
    # PORT=5000 define a porta em que a aplicação será executada.
    app.run(debug=True, port=5000)
