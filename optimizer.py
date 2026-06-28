# optimizer.py
# BasaKu Compiler — Code Optimizer (Constant Folding)
# Daffa Ardinsyah Putra | NIM: 231011400935
# Teknik Informatika — Universitas Pamulang

from ast import (
    ProgramNode, AssignmentNode, TulisNode, LamunNode, SakjekeNode,
    AngkaNode, TeksNode, BoolNode, VariabelNode,
    OperasiBinerNode, OperasiUnerNode,
)
from lexer import Lexer
from parser import Parser

OP_MAP = {
    "PLUS" : lambda a, b: a + b,
    "MINUS": lambda a, b: a - b,
    "KALI" : lambda a, b: a * b,
    "BAGI" : lambda a, b: a / b,
    "EQ"   : lambda a, b: a == b,
    "NEQ"  : lambda a, b: a != b,
    "LT"   : lambda a, b: a < b,
    "GT"   : lambda a, b: a > b,
    "LTE"  : lambda a, b: a <= b,
    "GTE"  : lambda a, b: a >= b,
    "lan"  : lambda a, b: a and b,
    "utawa": lambda a, b: a or b,
}


def is_constant(node):
    return isinstance(node, (AngkaNode, TeksNode, BoolNode))


def node_value(node):
    return node.value


def fold(node):
    """Rekursif: kalau semua bagian konstan, langsung hitung; kalau tidak, biarkan."""

    if isinstance(node, ProgramNode):
        return ProgramNode([fold(s) for s in node.statements])

    elif isinstance(node, AssignmentNode):
        return AssignmentNode(node.name, fold(node.value))

    elif isinstance(node, TulisNode):
        return TulisNode(fold(node.value))

    elif isinstance(node, LamunNode):
        cond    = fold(node.condition)
        if_body = [fold(s) for s in node.if_body]
        els_body = [fold(s) for s in node.else_body] if node.else_body else None
        return LamunNode(cond, if_body, els_body)

    elif isinstance(node, SakjekeNode):
        cond = fold(node.condition)
        body = [fold(s) for s in node.body]
        return SakjekeNode(cond, body)

    elif isinstance(node, OperasiBinerNode):
        left  = fold(node.left)
        right = fold(node.right)
        if is_constant(left) and is_constant(right) and node.op in OP_MAP:
            try:
                result = OP_MAP[node.op](node_value(left), node_value(right))
                if isinstance(result, bool):
                    return BoolNode(result)
                if isinstance(result, (int, float)):
                    return AngkaNode(result)
                return TeksNode(str(result))
            except Exception:
                pass
        return OperasiBinerNode(left, node.op, right)

    elif isinstance(node, OperasiUnerNode):
        operand = fold(node.operand)
        if is_constant(operand):
            if node.op == "dudu":
                return BoolNode(not node_value(operand))
            if node.op == "-":
                return AngkaNode(-node_value(operand))
        return OperasiUnerNode(node.op, operand)

    return node


# ─────────────────────────────────────────────────────────────────────────────
#  STANDALONE TEST
# ─────────────────────────────────────────────────────────────────────────────
if __name__ == "__main__":
    sample = """cacah = 0
x = 2 + 3 * 4
y = dudu salah
z = cacah + 1
"""
    print("=== BASAKU OPTIMIZER — Constant Folding ===\n")
    print("Kode sumber:")
    print(sample)

    lexer  = Lexer(sample)
    tokens = lexer.tokenize()
    parser = Parser(tokens)
    tree   = parser.parse()

    print("Sebelum optimasi:")
    for stmt in tree.statements:
        print(" ", stmt)

    optimized = fold(tree)
    print("\nSesudah optimasi:")
    for stmt in optimized.statements:
        print(" ", stmt)
