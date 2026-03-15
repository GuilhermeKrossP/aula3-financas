from utilitarios import (
    cadastrar_categoria,
    cadastrar_transacao,
    saldo_total,
)

# categorias
categoria_receitas = cadastrar_categoria("Receitas")
categoria_contas = cadastrar_categoria("Contas fixas")
categoria_lazer = cadastrar_categoria ("lazer")
categoria_viagens = cadastrar_categoria("Viagens")

t1 = cadastrar_transacao(
    descricao = "Salário janeiro / 2024",
    valor = 1000.0,
    categoria = categoria_receitas
)
t2 = cadastrar_transacao(
    descricao = "Mesada mamae",
    valor = 50.0,
    categoria = categoria_receitas
)

t3 = cadastrar_transacao(
    descricao = "Ingresso SHOW",
    valor = -150.0,
    categoria = categoria_lazer
)
t4 = cadastrar_transacao(
    descricao = "Conta de luz",
    valor = -100.0,
    categoria = categoria_contas
)
t5 = cadastrar_transacao(
    descricao = "Disney",
    valor = -400.0,
    categoria = categoria_viagens
)

total = saldo_total()
print ("Saldo total: ", total)