from dataclasses import dataclass
from categoria import Categoria #estamos usando esse comando para puxar a classe categoria.

@dataclass
class Transacao:
    descricao: str
    valor: float
    categoria: Categoria

    def exibir(self):
        print (f"DESCRIÇÃO: {self.descricao} | VALOR: {self.valor} | CATEGORIA: {self.categoria.nome}") #nesse self.categoria nos estamos puxando a classe para dentro da variavel, e depois acrescenta o dado desejado.