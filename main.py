"""Sebo Encontro dos Rios: Sistema de Controle de Acervo

Executar com: python main.py
"""


import crud
import dados
from arquivo import carregar_acervo, carregar_vendas
from utils import pausar, titulo_secao


def iniciar_dados():
    """RF01 - Carregar Acervo: Ao iniciar, o sistema lê os livros do arquivo de dados."""
    livros, proximo_codigo, aviso = carregar_acervo()
    dados.acervo.extend(livros)
    dados.isbns_cadastrados.update(livro["isbn"] for livro in livros)
    dados.controle["proximo_codigo"] = proximo_codigo
    dados.vendas.extend(carregar_vendas())
    if aviso:
        print(f"!! {aviso}!!")
    else:
        print(f"Acervo carregado: {len(livros)} livro(s).")


def exibir_menu():
    """RF01 - Menu Principal: Exibir as opções numeradas e voltar ao menu após cada operação, até o usuário escolher sair."""
    titulo_secao("Sebo Encontro dos Rios")
    print(f" Livros cadastrados: {len(dados.livros)}")
    print("-" * 44)
    print(" 1 - Cadastrar livro")
    print(" 2 - Listar livros")
    print(" 3 - Buscar livro")
    print(" 4 - Editar livro")
    print(" 5 - Registrar venda")
    print(" 6 - Excluir livro")
    print(" 7 - Relatórios")
    print(" 8 - Sair") 


def main():
    """Loop princiapl: mostra o menu até o usuário escoler sair."""
    acoes = {
        "1": crud.cadastrar_livro,
        "2": crud.listar_livros,
        "3": crud.buscar_livro,
        "4": crud.editar_livro,
        "5": crud.vender_livro,
        "6": crud.excluir_livros,

    }

    
    iniciar_dados()
    
    executando =  True
    while executando:
        exibir_menu()
        opcao = input("Escolha uma opção: ").strip()

        if opcao in acoes:
            acoes[opcao}()
            pausar()
        elif opcao == "7":
            crud.menu_relatorios()
        elif opcao == "8":
            executando = False
        else:
            print(" X Opção inválida! Escolha um número do menu.")

    #RF11 - Sair: Encerrar o programa com uma mensagem de despedida.
    print("Obrigado por usar o sistema do Sebo Encontro dos Rios, e até logo."

if __name__ == "__main__":
    try:
        main()
    except (KeyboardInterrupt, EOFError):
        """Ctrl+C não perde nada, pois cada operação foi salva no arquivo."""
        print("\n\nPrograma encerrado. Os dados já estavam salvos. Até logo!")
        
