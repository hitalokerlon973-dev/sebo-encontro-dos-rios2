import math



def validar_texto(texto):
    """
    Verifica se um texto foi preenchido corretamente.
    """
    return texto.strip() != ""


def validar_isbn(isbn):
    """
    Verifica se o ISBN possui exatamente 13 dígitos.
    """
    return isbn.isdigit() and len(isbn) == 13


def validar_preco(preco):
    """
    Verifica se o preço é maior que zero.
    """
    return math.isfinite(preco) and preco > 0


def validar_quantidade(quantidade):
    """
    Verifica se a quantidade não é negativa.
    """
    # BUG: esta função chamava math.isinfinite e o módulo
    # math não estava importado, causando erro ao cadastrar ou editar preço.
    # Correção: import math no topo e uso de math.isfinite.
    return quantidade >= 0

def titulo_secao(texto):
    """
    Exibe um título de seção destacado.
    """
    print("\n" + "=" * 44)
    print(f" {texto}")
    print("=" * 44)


def pausar():
    """
    Aguarda o usuário antes de voltar ao menu.
    """
    input("\nPressione Enter para voltar ao menu...")
