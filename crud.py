import dados
from arquivo import salvar_livros, salvar_vendas

from utils import (
    titulo_secao,
    pausar,
    validar_texto,
    validar_isbn,
    validar_preco,
    validar_quantidade
)


def cadastrar_livro():
    """
    Cadastra um novo livro no sistema.
    """
    print("\n--- CADASTRO DE LIVRO ---")

    titulo = input("Digite o título do livro: ")
    autor = input("Digite o nome do autor: ")
    isbn = input("Digite o ISBN (13 dígitos): ")

    if not validar_texto(titulo):
        print("Erro: o título não pode ficar vazio.")
        return

    if not validar_texto(autor):
        print("Erro: o autor não pode ficar vazio.")
        return

    if not validar_isbn(isbn):
        print("Erro: o ISBN deve possuir exatamente 13 dígitos.")
        return

    if isbn in dados.isbns_cadastrados:
        print("Erro: este ISBN já está cadastrado.")
        return

    print("\nGêneros disponíveis:")

    for indice, genero in enumerate(dados.GENEROS, start=1):
        print(f"{indice} - {genero}")

    opcao_genero = input("Escolha o gênero do livro: ")

    if not opcao_genero.isdigit():
        print("Erro: escolha uma opção numérica.")
        return

    opcao_genero = int(opcao_genero)

    if opcao_genero < 1 or opcao_genero > len(dados.GENEROS):
        print("Erro: gênero inválido.")
        return

    genero = dados.GENEROS[opcao_genero - 1]

    print("\nEstados de conservação:")

    for indice, estado in enumerate(dados.estados_conservacao, start=1):
        print(f"{indice} - {estado}")

    opcao_estado = input("Escolha o estado de conservação: ")

    if not opcao_estado.isdigit():
        print("Erro: escolha uma opção numérica.")
        return

    opcao_estado = int(opcao_estado)

    if opcao_estado < 1 or opcao_estado > len(dados.estados_conservacao):
        print("Erro: estado de conservação inválido.")
        return

    estado = dados.estados_conservacao[opcao_estado - 1] 
    
    try:
        preco = float(input("Digite o preço do livro: R$ ").replace(",", "."))

    except ValueError:
        print("Erro: digite um preço válido.")
        return

    if not validar_preco(preco):
        print("Erro: o preço deve ser maior que zero.")
        return

    try:
        quantidade = int(input("Digite a quantidade de livros: "))

    except ValueError:
        print("Erro: digite uma quantidade válida.")
        return

    if not validar_quantidade(quantidade):
        print("Erro: a quantidade não pode ser negativa.")
        return

    codigo = dados.proximo_codigo

    livro = {
        "codigo": codigo,
        "titulo": titulo,
        "autor": autor,
        "isbn": isbn,
        "genero": genero,
        "estado": estado,
        "preco": preco,
        "quantidade": quantidade
    }

    dados.livros.append(livro)
    dados.isbns_cadastrados.add(isbn)
    dados.proximo_codigo += 1
    salvar_livros(dados.livros)
    print("\n Livro cadastrado com sucesso!")
    print(f"Código do livro: {codigo}")

    
def listar_livros():
    """
    Exibe todos os livros cadastrados no sistema.
    """
    print("\n--- LISTA DE LIVROS ---")

    if not dados.livros:
        print("Nenhum livro cadastrado.")
        return

    for livro in dados.livros:
        print("-------------------------")
        print(f"Código: {livro['codigo']}")
        print(f"Título: {livro['titulo']}")
        print(f"Autor: {livro['autor']}")
        print(f"ISBN: {livro['isbn']}")
        print(f"Gênero: {livro['genero']}")
        print(f"Conservação: {livro['estado']}")
        print(f"Preço: R$ {livro['preco']:.2f}")
        print(f"Quantidade: {livro['quantidade']}")

def buscar_livro():
    """
    Busca um livro pelo título ou ISBN.
    """
    print("\n--- BUSCAR LIVRO ---")

    busca = input("Digite o título ou ISBN do livro: ").strip().lower()

    if not busca:
        print("Erro: digite alguma informação para buscar.")
        return

    encontrados = [
        livro for livro in dados.livros
        if busca in livro["titulo"].lower()
        or busca == livro["isbn"]
    ]

    if not encontrados:
        print("Nenhum livro encontrado.")
        return

    for livro in encontrados:
        print("-------------------------")
        print(f"Código: {livro['codigo']}")
        print(f"Título: {livro['titulo']}")
        print(f"Autor: {livro['autor']}")
        print(f"ISBN: {livro['isbn']}")
        print(f"Gênero: {livro['genero']}")
        print(f"Conservação: {livro['estado']}")
        print(f"Preço: R$ {livro['preco']:.2f}")
        print(f"Quantidade: {livro['quantidade']}")


def editar_livro():
    """
    Edita as informações de um livro cadastrado.
    """
    print("\n--- EDITAR LIVRO ---")

    try:
        codigo = int(input("Digite o código do livro: "))
    except ValueError:
        print("Erro: digite um código válido.")
        return

    livro = next(
        (livro for livro in dados.livros if livro["codigo"] == codigo),
        None
    )

    if livro is None:
        print("Livro não encontrado.")
        return

    print("\nLivro encontrado!")
    print(f"Título atual: {livro['titulo']}")
    print(f"Autor atual: {livro['autor']}")

    #As alterações só são aplicadas ao livro no final, se  tudo estiver válido.
    alteracoes = {}

    novo_titulo = input("Novo título (Enter para manter): ").strip()
    if novo_titulo:
        if not validar_texto(novo_titulo):
            print("Título inválido.")
            return
        alteracoes["titulo"] = novo_titulo

    novo_autor = input("Novo autor (Enter para manter): ").strip()
    if novo_autor:
        if not validar_texto(novo_autor):
            print("Autor inválido.")
            return
        alteracoes["autor"] = novo_autor

    novo_isbn = input("Novo ISBN (Enter para manter): ").strip()

    if novo_isbn and novo_isbn != livro["isbn"]:
        if not validar_isbn(novo_isbn):
            print("Erro: ISBN deve possuir 13 dígitos.")
            return

        if novo_isbn in dados.isbns_cadastrados:
            print("Erro: este ISBN já está cadastrado.")
            return

        alteracoes["isbn"] = novo_isbn

    print("\nGêneros disponíveis:")
    for indice, genero in enumerate(dados.GENEROS, start=1):
        print(f"{indice} - {genero}")

    opcao = input("Novo gênero (Enter para manter): ").strip()

    if opcao:
        if not opcao.isdigit() or not 1 <= int(opcao) <= len(dados.GENEROS):
            print("Gênero inválido.")
            return
        alteracoes["genero"] = dados.GENEROS[int(opcao) - 1]

    print("\nEstados de conservação:")
    for indice, estado in enumerate(dados.estados_conservacao, start=1):
        print(f"{indice} - {estado}")

    opcao = input("Novo estado (Enter para manter): ").strip()

    if opcao:
        if not opcao.isdigit() or not 1 <= int(opcao) <= len(dados.estados_conservacao):
            print("Estado inválido.")
            return
        alteracoes["estado"] = dados.estados_conservacao[int(opcao) - 1]

    novo_preco = input("Novo preço (Enter para manter): ").strip()

    if novo_preco:
        try:
            preco = float(novo_preco.replace(",", "."))
        except ValueError:
            print("Preço inválido.")
            return

        if not validar_preco(preco):
            print("O preço deve ser maior que zero.")
            return

        alteracoes["preco"] = preco

    nova_quantidade = input("Nova quantidade (Enter para manter): ").strip()

    if nova_quantidade:
        try:
            quantidade = int(nova_quantidade)
        except ValueError:
            print("Quantidade inválida.")
            return

        if not validar_quantidade(quantidade):
            print("A quantidade não pode ser negativa.")
            return

        alteracoes["quantidade"] = quantidade

    if not alteracoes:
        print("\nNenhuma alteração informada.")
        return

    if "isbn" in alteracoes:
        dados.isbns_cadastrados.discard(livro["isbn"])
        dados.isbns_cadastrados.add(alteracoes["isbn"])

    livro.update(alteracoes)
    salvar_livros(dados.livros)

    print("\nLivro atualizado com sucesso!")

def vender_livro():
    """Registra a venda de um livro e atualiza o estoque."""
    print("\n--- REGISTRAR VENDA ---")

    try:
        codigo = int(input("Digite o código do livro: "))
    except ValueError: 
        print("Erro: digite um código válido.")
        return

    livro = next(
        (livro for livro in dados.livros if livro["codigo"] == codigo),
        None
    )

    if livro is None:
        print("Livro não encontrado.")
        return

    print(f"\nLivro: {livro['titulo']} ({livro['autor']})")
    print(f"Preço unitário: R$ {livro['preco']:.2f}")
    print(f"Em estoque: {livro['quantidade']}")

    # BUG: este "if" estava com indentação a mais, o que gerava
    # IndentationError e impedia o programa inteiro de abrir.
    # Correção: alinhado o nível com o resto da função.
    if livro["quantidade"] == 0:
        print("Erro: livro sem estoque disponível.")
        return

    try:
        quantidade = int(input("Quantidade a vender: "))
    except ValueError:
        print("Erro: digite uma quantidade válida.")
        return
    
    if quantidade <= 0:
        print("Erro: a quantidade deve ser maior que zero.")
        return

    if quantidade > livro["quantidade"]:
        print(f"Erro: estoque insuficiente (disponível: {livro['quantidade']}).")
        return

    total = round(quantidade * livro["preco"], 2)
    
    livro["quantidade"] -= quantidade

    dados.vendas.append({
        "codigo": livro["codigo"],
        "titulo": livro["titulo"],
        "quantidade": quantidade,
        "valor_unitario": livro["preco"],
        "total": total
    })

    salvar_livros(dados.livros)
    salvar_vendas(dados.vendas)
    print("\nVenda registrada com sucesso!")
    print(f"Quantidade vendida: {quantidade}")
    print(f"Total da venda: R$ {total:.2f}")
    print(f"Estoque restante: {livro['quantidade']}")



def excluir_livros():
    """Remove um livro já cadastrado no sistema."""
    print("\n--- EXCLUIR LIVRO ---")

    try:
        codigo = int(input("Digite o código do livro: "))
    except ValueError:
        print("Erro: digite um código válido.")
        return

    livro = next(
        (livro for livro in dados.livros if livro["codigo"] == codigo),
        None
    )

    if livro is None:
        print("Livro não encontrado.")
        return

    print(f"\nLivro: {livro['titulo']} ({livro['autor']})")
    print(f"ISBN: {livro['isbn']}")
    print(f"Quantidade em estoque: {livro['quantidade']}")

    confirmacao = input("\nTem certeza que deseja excluir este livro? (s/n): ").strip().lower()

    if confirmacao != "s":
        print("Exclusão cancelada.")
        return

    dados.livros.remove(livro)
    dados.isbns_cadastrados.discard(livro["isbn"])
    salvar_livros(dados.livros)

    print("\nLivro excluído com sucesso!")


def relatorio_estoque_baixo():
    """Mostrar os livros com quantidade menor ou igual a 2."""
    print("\n--- RELATÓRIO DE ESTOQUE BAIXO ---")

    baixo_estoque = [
        livro for livro in dados.livros
        if livro["quantidade"] <= 2
    ]

    if not baixo_estoque:
        print("Nenhum livro com estoque baixo.")
        return

    for livro in baixo_estoque:
        print("-------------------------")
        print(f"Código: {livro['codigo']}")
        print(f"Título: {livro['titulo']}")
        print(f"Autor: {livro['autor']}")
        print(f"Quantidade: {livro['quantidade']}")

    print("-------------------------")
    print(f"Total de livros com estoque baixo: {len(baixo_estoque)}")


def relatorio_por_genero():
    """Mostrar quantidade de livros cadastrados em cada gênero."""
    print("\n--- RELATÓRIO POR GÊNERO ---")

    if not dados.livros:
        print("Nenhum livro cadastrado.")
        return

    totais = {genero: {"titulos": 0, "unidades": 0} for genero in dados.GENEROS}

    for livro in dados.livros:
        info = totais.setdefault(livro["genero"], {"titulos": 0, "unidades": 0})
        info["titulos"] += 1
        info["unidades"] += livro["quantidade"]

    for genero, info in totais.items():
        print(f"{genero}: {info['titulos']} título(s), {info['unidades']} unidade(s)")


def relatorio_financeiro():
    """Calcular o valor total do estoque(preço x quantidade de cada livro)."""
    print("\n--- RELATÓRIO FINANCEIRO ---")


    if not dados.livros:
        print("Nenhum livro cadastrado.")
        return

    valor_total = 0
    total_unidades = 0

    for livro in dados.livros:
        subtotal = livro["preco"] * livro["quantidade"]
        valor_total += subtotal
        total_unidades += livro["quantidade"]
        print(
            f"{livro['titulo']}: {livro['quantidade']} x "
            f"R$ {livro['preco']:.2f} = R$ {subtotal:.2f}"
        )

    print("-------------------------")
    print(f"Total de unidades em estoque: {total_unidades}")
    print(f"Valor total do estoque: R$ {valor_total:.2f}")



def menu_relatorios():
    """Submenu de relatórios."""
    opcoes = {
        "1": relatorio_estoque_baixo,
        "2": relatorio_por_genero,
        "3": relatorio_financeiro,

    }

    while True:
        titulo_secao("Relatórios")
        print(" 1 - Estoque baixo")
        print(" 2 - Livros por gênero")
        print(" 3 - Financeiro(valor total do estoque)")
        print(" 0 - Voltar")

        opcao = input("Escolha uma opção: ").strip()

        if opcao == "0":
            return
        elif opcao in opcoes:
            opcoes[opcao]()
            pausar()
        else: 
            print(" X Opção inválida! Escolha um número do menu.")
    
    
                                
                                         
    
                                                         
    
    
   
