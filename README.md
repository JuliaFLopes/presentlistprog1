# Lista de Presentes


## Descrição do projeto

O projeto **Lista de Presentes** é um aplicativo desktop desenvolvido em Python para organizar sugestões de presentes por pessoa.

Com ele, é possível cadastrar pessoas, informar parentesco e aniversário, adicionar presentes para cada uma delas e controlar o status de cada presente. Os dados são salvos automaticamente no arquivo `presentes.json`, permitindo que as informações continuem disponíveis após fechar o programa.

## Funcionalidades

- Cadastrar pessoas com nome, parentesco e aniversário.
- Editar dados de pessoas cadastradas.
- Excluir pessoas e seus respectivos presentes.
- Adicionar presentes para uma pessoa selecionada.
- Editar o status de um presente.
- Excluir presentes.
- Salvar os dados automaticamente em arquivo JSON.

## Status dos presentes

Os presentes podem ter um dos seguintes status:

- `sugestão`
- `próximo a comprar`
- `comprado`

## Bibliotecas utilizadas

O projeto utiliza apenas bibliotecas da biblioteca padrão do Python:

- `tkinter`: criação da interface gráfica.
- `tkinter.ttk`: componentes visuais da interface.
- `tkinter.messagebox`: exibição de mensagens e confirmações.
- `tkinter.simpledialog`: janelas para entrada de dados.
- `json`: leitura e gravação dos dados no arquivo `presentes.json`.
- `os`: verificação da existência do arquivo de dados.

Não é necessário instalar bibliotecas externas.

## Instruções de execução passo a passo

### 1. Verificar se o Python está instalado

No terminal, execute:

```bash
python --version
```

Se esse comando não funcionar, tente:

```bash
python3 --version
```

### 2. Acessar a pasta do projeto

Entre na pasta onde estão os arquivos do projeto:

```bash
cd caminho/para/presentlistprog1
```

### 3. Executar o programa

Execute o arquivo principal:

```bash
python main.py
```

Se o comando `python` apontar para uma versão antiga ou não estiver disponível, use:

```bash
python3 main.py
```

### 4. Usar o aplicativo

Na janela aberta, é possível:

- selecionar uma pessoa para visualizar seus presentes;
- adicionar, editar ou excluir pessoas;
- adicionar presentes para a pessoa selecionada;
- alterar o status dos presentes;
- excluir presentes.

### 5. Encerrar o programa

Feche a janela do aplicativo. Os dados cadastrados ficam salvos automaticamente no arquivo `presentes.json`.

## Estrutura do projeto

```text
.
├── dados.py
├── main.py
├── presentes.json
└── README.md
```

### `main.py`

Arquivo principal do projeto. Contém a interface gráfica feita com Tkinter e controla as ações do usuário na tela.

### `dados.py`

Contém as funções responsáveis por carregar, salvar, adicionar, editar e excluir os dados das pessoas e dos presentes.

### `presentes.json`

Arquivo usado para armazenar os dados do aplicativo.


## Formato dos dados

Exemplo de pessoa salva no arquivo `presentes.json`:

```json
{
    "nome": "Joana",
    "parentesco": "amiga",
    "aniversario": "15/03",
    "presentes": [
        {
            "item": "Livro",
            "status": "sugestão"
        }
    ]
}
```

## Observações

- O arquivo `presentes.json` deve ficar na mesma pasta dos arquivos Python.
- Caso `presentes.json` não exista, o aplicativo inicia com uma lista vazia.
- Se o arquivo JSON estiver corrompido, o programa começa com uma lista vazia.
