# Sebo Encontro dos Rios

>Sistema CRUD de livros(CREATE, READ, UPDATE, DELETE) completo em Python, com controle de estoque, registro de vendas e relatórios. Projeto para a disciplina de Programação I(UNIFSA)



##Como executar
**Requisitos:** Python 3.8 ou superior. Não há dependências externas.

```bash
python main.py
```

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

**Cadastrar um livro**

<img width="849" height="870" alt="image" src="https://github.com/user-attachments/assets/b21efa1c-b1f8-4c11-acca-ede27a189af5" />



**Listar os Livros**

<img width="736" height="742" alt="image" src="https://github.com/user-attachments/assets/44f7b6ac-9d4b-45a6-96cb-47002c103b52" />



**Buscar Livros**

<img width="633" height="596" alt="image" src="https://github.com/user-attachments/assets/72e5022f-38d7-400e-9fec-70b82895d704" />



**Editar Livros**

<img width="645" height="852" alt="image" src="https://github.com/user-attachments/assets/a3dfc692-0194-4925-abbc-f0808272f567" />



**Registrar Venda**

<img width="653" height="619" alt="image" src="https://github.com/user-attachments/assets/6a0f4689-8fcf-4f35-9ba9-38d81ef37278" />



**Excluir Livros**

<img width="783" height="565" alt="image" src="https://github.com/user-attachments/assets/3d7681d8-7bc5-419d-8498-d026b1ad41f9" />



**Submenu de Relatórios e Relatório de Estoque Baixo**

<img width="670" height="717" alt="image" src="https://github.com/user-attachments/assets/5c9ed163-ccf2-43b3-a2e9-a588c537a3fa" />



**Relatório por Gênero**

<img width="490" height="433" alt="image" src="https://github.com/user-attachments/assets/1b5e65e3-823c-4c94-97e0-5d770ed0ab0d" />



**Relatório Financeiro**

<img width="619" height="401" alt="image" src="https://github.com/user-attachments/assets/594b4972-df69-448b-9ceb-485cd7c352d5" />



**Saída do Sistema**

<img width="700" height="339" alt="image" src="https://github.com/user-attachments/assets/54fcb043-e6db-4964-96c1-03f84b003489" />
















##Autores
-Gustavo Patricio Silva(github.com/gustavo-lsr)
-Hitalo Kerlon Barbosa(github.com/hitalokerlon973-dev)



