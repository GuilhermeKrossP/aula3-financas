from categoria import Categoria
from transacao import Transacao

LISTA_CATEGORIAS = []
LISTA_TRANSACOES = []

def cadastrar_categoria(nome): #chamamos a função
    nova_categoria = Categoria(nome=nome) #instanciamos a categoria

    LISTA_CATEGORIAS.append(nova_categoria) #cadastramos na lista

    return nova_categoria #retornamos na lista

def cadastrar_transacao(descricao, valor, categoria):
    nova_transacao = Transacao(
        descricao = descricao,
        valor = valor,
        categoria=categoria
    ) 

    LISTA_TRANSACOES.append(nova_transacao) 

    return nova_transacao

def saldo_total():
    total = 0

    for t in LISTA_TRANSACOES:
        total = total + t.valor

    return total

