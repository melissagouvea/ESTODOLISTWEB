
# EsToDoList

> Sistema web de gerenciamento de tarefas desenvolvido com Python, Flask e MySQL, permitindo organizar atividades por categoria, prazo, prioridade e status.

**Autora:** Melissa Gomes Gouvêa  
**Turma:** Técnico em Desenvolvimento de Sistemas  
**Unidades curriculares:** Projetos de Software I, Programação Back-end e Banco de Dados  
**Professores:** João Paulo Lepinsk de Macedo | Rafael Ribas de Lima  
**Escola:** SESI/SENAI Itapeva

---

## Sobre o projeto

O EsToDoList é uma aplicação web desenvolvida para facilitar a organização e o gerenciamento de tarefas do dia a dia. O sistema permite cadastrar atividades, definir descrições, categorias, prazos e prioridades, além de acompanhar o andamento de cada tarefa. 

A aplicação possui autenticação por login, possibilita editar e excluir tarefas e permite visualizar seus respectivos status. O projeto foi desenvolvido como atividade prática de aprendizagem, integrando programação back-end, banco de dados e desenvolvimento de interfaces web.

## Funcionalidades

- [x] Entrar no sistema com login e sair (logout).
- [x] Proteger as páginas para usuários não autenticados.
- [x] Cadastrar tarefas com nome, descrição, categoria, prazo e prioridade.
- [x] Listar as tarefas cadastradas.
- [x] Exibir categoria, prazo, prioridade e status de cada tarefa.
- [x] Validar os dados do formulário.
- [x] Concluir tarefas.
- [x] Editar tarefas cadastradas.
- [x] Excluir tarefas com tela de confirmação.
- [ ] Reabrir tarefas concluídas.
- [ ] Publicar o sistema na internet (deploy).

## Telas

Adicione capturas de tela do sistema em funcionamento na pasta `docs/prints`.

| Login | Lista de tarefas |
|---|---|
| ![Tela de login](docs/prints/login.png) | ![Lista de tarefas](docs/prints/lista.png) |

| Cadastro de tarefa | Tarefa concluída |
|---|---|
| ![Formulário](docs/prints/formulario.png) | ![Tarefa concluída](docs/prints/reabrir.png) |

## Tecnologias utilizadas

| Parte | Tecnologia |
|---|---|
| Linguagem de programação | Python 3 |
| Framework web | Flask |
| Estrutura das páginas | HTML e Jinja2 |
| Estilização | CSS e Tailwind CSS |
| Banco de dados | MySQL |
| Conexão com o banco | mysql-connector-python |
| Controle de versão | Git e GitHub |

## Como executar o projeto

### Requisitos

- Python 3 instalado.
- MySQL Server.
- MySQL Workbench.
- Git instalado.

### 1. Baixar o projeto

```bash
git clone https://github.com/SEU-USUARIO/NOME-DO-REPOSITORIO.git
cd NOME-DO-REPOSITORIO
```

### 2. Instalar as bibliotecas

```bash
pip install flask mysql-connector-python
```

### 3. Criar o banco de dados

Abra o arquivo `scriptbd.sql` no MySQL Workbench e execute o script.

**Atenção:** confira o conteúdo do script antes de executá-lo. Caso ele contenha comandos para apagar e recriar o banco, os dados existentes poderão ser perdidos.

### 4. Configurar a conexão

No arquivo `database.py`, localize a função `conectar()` e confira as configurações:

- `host`: endereço do servidor MySQL.
- `user`: usuário do banco de dados.
- `password`: senha do usuário.
- `database`: nome do banco de dados.

Configure esses dados de acordo com o seu ambiente.

### 5. Executar a aplicação

No terminal do VS Code, execute:

```bash
python app.py
```

### 6. Acessar o sistema

Abra o navegador e acesse:

```text
http://localhost:5000
```

As credenciais de acesso para teste estão configuradas no arquivo `app.py`.

## Estrutura do projeto

```text
EsToDoList/
│
├── app.py
├── database.py
├── scriptbd.sql
├── README.md
│
├── static/
│   └── style.css
│
├── templates/
│   ├── base.html
│   ├── _mensagens.html
│   ├── index.html
│   ├── formulario.html
│   ├── confirmar_exclusao.html
│   ├── login.html
│   └── erro404.html
│
└── docs/
    └── prints/
```

## Rotas do sistema

| Rota | Método | Funcionalidade |
|---|---|---|
| `/` | GET | Exibe a lista de tarefas. |
| `/login` | GET e POST | Exibe o formulário e verifica as credenciais. |
| `/logout` | GET | Encerra a sessão do usuário. |
| `/adicionar` | GET e POST | Exibe o formulário e cadastra uma tarefa. |
| `/editar/<id>` | GET e POST | Exibe e atualiza uma tarefa. |
| `/concluir/<id>` | POST | Altera o status da tarefa para Concluída. |
| `/reabrir/<id>` | POST | Retorna uma tarefa concluída para Pendente. |
| `/excluir/<id>` | GET e POST | Exibe a confirmação e exclui uma tarefa. |

## Banco de dados

O projeto utiliza o MySQL para armazenar as informações das tarefas.

A tabela principal é chamada `tarefa` e possui as seguintes colunas:

| Coluna | Tipo | Descrição |
|---|---|---|
| `idTarefa` | INT | Identificador único da tarefa. |
| `nomeTarefa` | VARCHAR(30) | Nome da tarefa. |
| `descricao` | VARCHAR(100) | Descrição da atividade. |
| `categoria` | VARCHAR(30) | Categoria da tarefa. |
| `dataPrazo` | DATE | Data limite para realização. |
| `prioridade` | ENUM | Prioridade ALTA, MEDIA ou BAIXA. |
| `status` | ENUM | Pendente, Concluída ou Não realizada. |

O identificador `idTarefa` é utilizado como chave primária da tabela.

## Desafio da Aula 19: Reabrir tarefa

### O problema

Antes da implementação dessa funcionalidade, quando uma tarefa era concluída por engano, não existia uma opção para retornar seu status. Dessa forma, ela permanecia marcada como concluída, mesmo que ainda precisasse ser realizada.

### Como resolvi

A solução consiste em adicionar uma funcionalidade que permite alterar novamente o status da tarefa para Pendente.

- **Em `database.py`:** criação da função `reabrir_tarefa()`, responsável por atualizar o status no banco de dados utilizando o comando SQL `UPDATE`.
- **Em `app.py`:** criação da rota `/reabrir/<id>`, responsável por localizar a tarefa, verificar seu status e chamar a função de reabertura.
- **Em `index.html`:** inclusão de um botão Reabrir, exibido somente quando a tarefa está com status Concluída.

### O que aprendi

Com esse desafio, pude compreender melhor a integração entre o banco de dados, as rotas do Flask e os templates HTML. Também pratiquei a atualização de registros no MySQL e a utilização de condições no Jinja para exibir elementos de acordo com o status de cada tarefa.

## Limitações conhecidas

- A chave secreta da sessão, a senha do MySQL e as credenciais de teste estão definidas diretamente no código.
- O sistema possui apenas um usuário de teste e ainda não conta com cadastro de novos usuários.
- A aplicação ainda precisa ser preparada para publicação em um ambiente de produção.

## Próximos passos

- [ ] Publicar o sistema na internet (deploy).
- [ ] Armazenar informações sensíveis em variáveis de ambiente.
- [ ] Implementar cadastro de usuários.
- [ ] Adicionar filtros por categoria e prioridade.
- [ ] Implementar pesquisa de tarefas pelo nome.

## Autora

**Melissa Gomes Gouvêa**

Projeto desenvolvido para fins educacionais nas unidades curriculares de Projetos de Software I, Programação Back-end e Banco de Dados, no SESI/SENAI Itapeva.
