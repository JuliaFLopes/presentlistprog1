# Lista de Presentes

Aplicativo desktop simples para organizar ideias de presentes por pessoa. O projeto usa Python com Tkinter para a interface gráfica e salva os dados localmente em um arquivo JSON.

## Funcionalidades

- Cadastrar pessoas com nome, parentesco e aniversário.
- Editar ou excluir pessoas cadastradas.
- Adicionar presentes para cada pessoa.
- Alterar o status de cada presente.
- Excluir presentes.
- Salvar as alterações automaticamente em `presentes.json`.

## Status dos presentes

Os presentes podem ter um dos seguintes status:

- `sugestão`
- `próximo a comprar`
- `comprado`

## Requisitos

- Python 3
- Tkinter

O Tkinter já vem instalado com muitas distribuições do Python. Em algumas distribuições Linux, pode ser necessário instalar o pacote separado da interface gráfica do Python.

## Como executar

Na pasta do projeto, execute:

```bash
python main.py
```

Se o comando `python` apontar para uma versão antiga, use:

```bash
python3 main.py
```

## Estrutura do projeto

```text
.
├── dados.py
├── main.py
├── presentes.json
└── README.md
```

### `main.py`

Contém a interface gráfica feita com Tkinter. É responsável por exibir as listas de pessoas e presentes, abrir janelas de cadastro e edição, e chamar as funções de manipulação dos dados.

### `dados.py`

Contém as funções de leitura, gravação e alteração dos dados, como adicionar pessoa, editar pessoa, adicionar presente, alterar status e excluir itens.

### `presentes.json`

Arquivo onde os dados são salvos. Ele guarda a lista de pessoas e os presentes associados a cada uma.

## Formato dos dados

Exemplo de uma pessoa salva no JSON:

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

- As alterações feitas pelo aplicativo são salvas automaticamente.
- O arquivo `presentes.json` precisa ficar na mesma pasta dos arquivos Python.
- Se `presentes.json` não existir, o aplicativo inicia com uma lista vazia.
