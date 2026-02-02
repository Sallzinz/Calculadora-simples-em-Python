#Dependencias Importantissimas
import math
import ast
import operator


# Não apaga essa coisa aqui, ele precisa existir!
operadores = {
    ast.Add: operator.add,
    ast.Sub: operator.sub,
    ast.Mult: operator.mul,
    ast.Div: operator.truediv,
    ast.Pow: operator.pow,
    ast.USub: operator.neg,
}

#Entrada, se tu mexer em uma virgula essa merda nunca mais volta.

def calcular_expressao(expr):
    def avaliar(node):
        if isinstance(node, ast.Constant):  # números
            return node.value
        elif isinstance(node, ast.Num):  # compatibilidade para os newbas que usam versão antiga do .py
            return node.n
        elif isinstance(node, ast.BinOp):
            return operadores[type(node.op)](avaliar(node.left), avaliar(node.right))
        elif isinstance(node, ast.UnaryOp):
            return operadores[type(node.op)](avaliar(node.operand))
        else:
            raise TypeError("Expressão Inválida")

    arvore = ast.parse(expr, mode="eval")
    return avaliar(arvore.body)

#Saida. Dá pra deixar isso melhor S2

while True:
    conta = input("Digite a expressão (ou sair): ")
    if conta.lower() == "sair":
        break
    try:
        print("Resultado:", calcular_expressao(conta))
    except Exception as e:
        print("Erro:", e)