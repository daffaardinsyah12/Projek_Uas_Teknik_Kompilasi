# visual.py
# BasaKu Compiler — AST Visualizer (Tree Printer)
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


def print_tree(node, prefix="", is_last=True):
    """Cetak AST dalam bentuk pohon ASCII."""
    connector = "└── " if is_last else "├── "
    child_prefix = prefix + ("    " if is_last else "│   ")

    if isinstance(node, ProgramNode):
        print(prefix + "ProgramNode")
        for i, stmt in enumerate(node.statements):
            print_tree(stmt, child_prefix, i == len(node.statements) - 1)

    elif isinstance(node, AssignmentNode):
        print(prefix + connector + f"AssignmentNode [{node.name}]")
        print_tree(node.value, child_prefix, True)

    elif isinstance(node, TulisNode):
        print(prefix + connector + "TulisNode (print)")
        print_tree(node.value, child_prefix, True)

    elif isinstance(node, LamunNode):
        print(prefix + connector + "LamunNode (if)")
        children = [("condition", node.condition),
                    ("if_body",   node.if_body),
                    ("else_body", node.else_body)]
        non_none = [(k, v) for k, v in children if v is not None]
        for i, (label, val) in enumerate(non_none):
            last = (i == len(non_none) - 1)
            conn2 = "└── " if last else "├── "
            pr2   = child_prefix + ("    " if last else "│   ")
            print(child_prefix + conn2 + label + ":")
            if isinstance(val, list):
                for j, stmt in enumerate(val):
                    print_tree(stmt, pr2, j == len(val) - 1)
            else:
                print_tree(val, pr2, True)

    elif isinstance(node, SakjekeNode):
        print(prefix + connector + "SakjekeNode (while)")
        print(child_prefix + "├── condition:")
        print_tree(node.condition, child_prefix + "│   ", True)
        print(child_prefix + "└── body:")
        for i, stmt in enumerate(node.body):
            print_tree(stmt, child_prefix + "    ", i == len(node.body) - 1)

    elif isinstance(node, OperasiBinerNode):
        op_map = {
            "PLUS":"+" , "MINUS":"-", "KALI":"*", "BAGI":"/",
            "EQ":"==", "NEQ":"!=", "LT":"<", "GT":">",
            "LTE":"<=", "GTE":">=", "lan":"lan", "utawa":"utawa",
        }
        sym = op_map.get(node.op, node.op)
        print(prefix + connector + f"OperasiBinerNode [{sym}]")
        print_tree(node.left,  child_prefix, False)
        print_tree(node.right, child_prefix, True)

    elif isinstance(node, OperasiUnerNode):
        print(prefix + connector + f"OperasiUnerNode [{node.op}]")
        print_tree(node.operand, child_prefix, True)

    elif isinstance(node, AngkaNode):
        print(prefix + connector + f"AngkaNode ({node.value})")

    elif isinstance(node, TeksNode):
        print(prefix + connector + f"TeksNode ({repr(node.value)})")

    elif isinstance(node, BoolNode):
        print(prefix + connector + f"BoolNode ({'bener' if node.value else 'salah'})")

    elif isinstance(node, VariabelNode):
        print(prefix + connector + f"VariabelNode ({node.name})")

    else:
        print(prefix + connector + repr(node))


# ─────────────────────────────────────────────────────────────────────────────
#  STANDALONE TEST
# ─────────────────────────────────────────────────────────────────────────────
if __name__ == "__main__":
    sample = """umur = 20
lamun umur >= 18:
    tulis "Wis diwasa"
yen_ora:
    tulis "Isih cilik"
"""
    print("=== BASAKU AST VISUALIZER ===\n")
    lexer  = Lexer(sample)
    tokens = lexer.tokenize()
    parser = Parser(tokens)
    tree   = parser.parse()

    print("AST Tree:")
    print_tree(tree)
