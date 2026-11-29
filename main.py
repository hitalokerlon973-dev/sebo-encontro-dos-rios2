"""Sebo Encontro dos Rios: Sistema de Controle de Acervo

Executar com: python main.py
"""


import crud
import dados
from arquivo import carregar_acervo
from utils import pausar, titulo_secao


def iniciar_dados():
    """RF01 - Carregar Acervo: Ao iniciar, o sistema lê os livros do arquivo de dados."""
    livros, proximo_codigo, aviso = carregar_acervo()
    dados.acervo.extend(livros)
    dados.isbns_cadastrados.update(livro["isbn"] for livro in livros)
    dados.controle["proximo_codigo"] = proximo_codigo
    if aviso:
        print(f"!! {aviso}!!")
    else:
        print(f"Acervo carregado: {len(livros)} livro(s).")


def exibir_menu():
    """RF01 - Menu Principal: Exibir as opções numeradas e voltar ao menu após cada operação, até o usuário escolher sair."""
    titulo_secao("Sebo Encontro dos Rios")
    print(" 1 - Cadastrar livro")
    print(" 2 - Listar acervo")
    print(" 3 - Buscar livro")
    print(" 4 - Editar livro")
    print(" 5 - Registrar venda")
    print(" 6 - Excluir livro")
    print(" 7 - Relatórios")
    print(" 8 - Sair") 


def main():
    """Loop princiapl: mostra o menu até o usuário escoler sair."""
    iniciar_dados()
    acervo = dados.acervo
    isbns = dados.isbns_cadastrados
    controle = dados.controle

    executando =  True
    while executando:
        exibir_menu()
        opcao = input("Escolha uma opção: ").strip()

        if opcao == "1":
            crud.cadastrar_livro(acervo, isbns, controle)
        elif opcao == "2":
            crud.listar_livros(acervo)
        elif opcao == "3":
            crud.buscar_livro(acervo)
        elif opcao == "4":
            crud.editar_livro(acervo, isbns, controle)
        elif opcao == "5":
            crud.registrar_venda(acervo, controle)
        elif opcao == "6":
            crud.excluir_livro(acervo, isbns, controle)
        elif opcao == "7":
            crud.menu_relatorios(acervo)
        elif opcao == "8":
            executando == False
            continue
        else:
            print(" X Opção inválida! Escolha um número do menu.")
            continue
        pausar()

    #RF11 - Sair: Encerrar o programa com uma mensagem de despedida.
    print("Obrigado por usar o sistema do Sebo Encontro dos Rios, e até logo."

if __name__ == "__main__":
    try:
        main()
    except (KeyboardInterrupt, EOFError):
        """Ctrl+C não perde nada, pois cada operação foi salva no arquivo."""
        print("\n\nPrograma encerrado. Os dados já estavam salvos. Até logo!")
        
