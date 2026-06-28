# code_generator.py
# BasaKu Compiler — Code Generator (menghasilkan kode Python)
# Daffa Ardinsyah Putra | NIM: 231011400935
# Teknik Informatika — Universitas Pamulang

from ast import (
    ProgramNode, AssignmentNode, TulisNode, LamunNode, SakjekeNode,
    AngkaNode, TeksNode, BoolNode, VariabelNode,
    OperasiBinerNode, OperasiUnerNode,
)
from lexer import Lexer
from parser import Parser
from optimizer import fold

OP_PYTHON = {
    "PLUS" : "+",
    "MINUS": "-",
    "KALI" : "*",
    "BAGI" : "/",
    "EQ"   : "==",
    "NEQ"  : "!=",
    "LT"   : "<",
    "GT"   : ">",
    "LTE"  : "<=",
    "GTE"  : ">=",
    "lan"  : "and",
    "utawa": "or",
}


class CodeGenerator:
    def __init__(self, indent_size=4):
        self.indent_size = indent_size

    def generate(self, node, level=0) -> str:
        pad = " " * (self.indent_size * level)

        if isinstance(node, ProgramNode):
            return "\n".join(self.generate(s, level) for s in node.statements)

        elif isinstance(node, AssignmentNode):
            val = self.generate(node.value, level)
            return f"{pad}{node.name} = {val}"

        elif isinstance(node, TulisNode):
            val = self.generate(node.value, level)
            return f"{pad}print({val})"

        elif isinstance(node, LamunNode):
            cond   = self.generate(node.condition, 0)
            lines  = [f"{pad}if {cond}:"]
            for stmt in node.if_body:
                lines.append(self.generate(stmt, level + 1))
            if node.else_body:
                lines.append(f"{pad}else:")
                for stmt in node.else_body:
                    lines.append(self.generate(stmt, level + 1))
            return "\n".join(lines)

        elif isinstance(node, SakjekeNode):
            cond  = self.generate(node.condition, 0)
            lines = [f"{pad}while {cond}:"]
            for stmt in node.body:
                lines.append(self.generate(stmt, level + 1))
            return "\n".join(lines)

        elif isinstance(node, AngkaNode):
            return str(int(node.value) if isinstance(node.value, float) and node.value.is_integer() else node.value)

        elif isinstance(node, TeksNode):
            return repr(node.value)

        elif isinstance(node, BoolNode):
            return "True" if node.value else "False"

        elif isinstance(node, VariabelNode):
            return node.name

        elif isinstance(node, OperasiBinerNode):
            left  = self.generate(node.left, 0)
            right = self.generate(node.right, 0)
            op    = OP_PYTHON.get(node.op, node.op)
            return f"({left} {op} {right})"

        elif isinstance(node, OperasiUnerNode):
            operand = self.generate(node.operand, 0)
            if node.op == "dudu":
                return f"(not {operand})"
            if node.op == "-":
                return f"(-{operand})"
            return operand

        return ""


# ─────────────────────────────────────────────────────────────────────────────
#  STANDALONE TEST
# ─────────────────────────────────────────────────────────────────────────────
if __name__ == "__main__":
    sample = """umur = 20
lamun umur >= 18:
    tulis "Wis diwasa, bisa milih!"
yen_ora:
    tulis "Isih cilik, durung bisa milih."
"""
    print("=== BASAKU CODE GENERATOR ===\n")
    print("Kode BasaKu:")
    print(sample)

    lexer     = Lexer(sample)
    tokens    = lexer.tokenize()
    parser    = Parser(tokens)
    tree      = parser.parse()
    optimized = fold(tree)
    gen       = CodeGenerator()
    py_code   = gen.generate(optimized)

    print("Kode Python hasil generate:")
    print("-" * 40)
    print(py_code)
    print("-" * 40)
    print("\nHasil eksekusi:")
    exec(py_code)
