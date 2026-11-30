# Sebo Encontro dos Rios

>Sistema CRUD de livros(CREATE, READ, UPDATE, DELETE) completo em Python, com controle de estoque, registro de vendas e relatórios. Projeto para a disciplina de Programação I(UNIFSA)



##Como executar
**Requisitos:** Python 3.8 ou superior. Não há dependências externas.

Execute de dentro da pasta do projeto. A pasta 'dados/' com os arquivos 'livros.json' e 'vendas.json' é criada automaticamente no primeiro salvamento.


##Funcionalidades

| Opção | Função | O que faz|
|-------|--------|----------|
| 1 | Cadastrar livro | Registra título, autor, ISBN, gênero, estado de conservação, preço e quantidade. |
| 2 | Listar livros | Mostra todos os livros do acervo. |
| 3 | Buscar livro | Procura por parte do título ou pelo ISBN completo. |
| 4 | Editar livro | Altera qualquer campo, basta dar Enter para manter o valor atual. |
| 5 | Registrar venda | Desconta do estoque e grava a venda com valor unitário e total. |
| 6 | Excluir livro | Remove o livro depois de uma confirmação (s/n). |
| 7 | Relatórios | Abre o submenu de relatórios (veja abaixo). |
| 8 | Sair | Encerra o programa. |

**Relatórios disponíveis**
- **Estoque baixo:** livros com 2 unidades ou menos.
- **Livros por gênero:** quantidade de títulos e de unidades em cada gênero.
- **Financeiro**: valor total do estoque (preço x quantidade de cada livro).

**Validações**
- Título e autor não podem ficar vazios.
- O ISBN precisa ter exatamente 13 dígitos e não pode se repetir.
- O preço deve ser maior que zero (aceita vírgula ou ponto).
- A quantidade não pode ser negativa.
- Não é possível vender mais do que há no estoque.
- Se o 'livros.json' estiver corrompido, o programa guarda um cópia como 'livros.json.corrompido' e começa com o acervo vazio.

**Gêneros:** Romance, Ficção, Cordel, Poesia, Didático, Infantil, Biografia e Outros.
**Estados de conservação:** Ótimo, Bom e Regular.



## Estrutura do projeto

```
├── main.py      # menu principal e loop do programa
├── crud.py      # operações de livros, vendas e relatórios
├── dados.py     # dados em memória (acervo, ISBNs, vendas) e constantes
├── arquivo.py   # leitura e gravação dos arquivos JSON
├── utils.py     # validações e funções de interface
└── dados/       # criada automaticamente
    ├── livros.json
    └── vendas.json
```

##Exemplos de Uso







##Autores
-Gustavo Patricio Silva(github.com/gustavo-lsr)
-Hitalo Kerlon Barbosa(github.com/hitalokerlon973-dev)



