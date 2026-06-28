# semantic.py
# BasaKu Compiler — Semantic Analyzer (Analisis Semantik)
# Daffa Ardinsyah Putra | NIM: 231011400935
# Teknik Informatika — Universitas Pamulang

from ast import (
    ProgramNode, AssignmentNode, TulisNode, LamunNode, SakjekeNode,
    AngkaNode, TeksNode, BoolNode, VariabelNode,
    OperasiBinerNode, OperasiUnerNode,
)
from lexer import Lexer
from parser import Parser

TYPE_ANGKA = "angka"
TYPE_TEKS  = "teks"
TYPE_BOOL  = "bool"
TYPE_UNKNOWN = "unknown"


class SemanticError(Exception):
    pass


class SemanticAnalyzer:
    def __init__(self):
        self.symbol_table = {}  # {nama_variabel: tipe_data}

    def analyze(self, node):
        if isinstance(node, ProgramNode):
            for stmt in node.statements:
                self.analyze(stmt)
            return TYPE_UNKNOWN

        elif isinstance(node, AssignmentNode):
            vtype = self.analyze(node.value)
            self.symbol_table[node.name] = vtype
            return vtype

        elif isinstance(node, TulisNode):
            self.analyze(node.value)
            return TYPE_UNKNOWN

        elif isinstance(node, LamunNode):
            ctype = self.analyze(node.condition)
            if ctype not in (TYPE_BOOL, TYPE_UNKNOWN):
                raise SemanticError(
                    f"Kondisi 'lamun' kudu boolean, dudu '{ctype}'."
                )
            for stmt in node.if_body:
                self.analyze(stmt)
            if node.else_body:
                for stmt in node.else_body:
                    self.analyze(stmt)
            return TYPE_UNKNOWN

        elif isinstance(node, SakjekeNode):
            ctype = self.analyze(node.condition)
            if ctype not in (TYPE_BOOL, TYPE_UNKNOWN):
                raise SemanticError(
                    f"Kondisi 'sakjeke' kudu boolean, dudu '{ctype}'."
                )
            for stmt in node.body:
                self.analyze(stmt)
            return TYPE_UNKNOWN

        elif isinstance(node, AngkaNode):
            return TYPE_ANGKA

        elif isinstance(node, TeksNode):
            return TYPE_TEKS

        elif isinstance(node, BoolNode):
            return TYPE_BOOL

        elif isinstance(node, VariabelNode):
            if node.name not in self.symbol_table:
                raise SemanticError(
                    f"Variabel '{node.name}' durung dideklarasi / isih kosong."
                )
            return self.symbol_table[node.name]

        elif isinstance(node, OperasiBinerNode):
            lt = self.analyze(node.left)
            rt = self.analyze(node.right)

            arith_ops = {"PLUS", "MINUS", "KALI", "BAGI"}
            compare_ops = {"EQ", "NEQ", "LT", "GT", "LTE", "GTE"}
            logic_ops = {"lan", "utawa"}

            if node.op in arith_ops:
                if lt == TYPE_TEKS or rt == TYPE_TEKS:
                    raise SemanticError(
                        f"Operasi aritmatika '{node.op}' ora bisa kanggo tipe teks."
                    )
                if lt == TYPE_BOOL or rt == TYPE_BOOL:
                    raise SemanticError(
                        f"Operasi aritmatika '{node.op}' ora bisa kanggo tipe boolean."
                    )
                return TYPE_ANGKA

            if node.op in compare_ops:
                if lt != rt and lt != TYPE_UNKNOWN and rt != TYPE_UNKNOWN:
                    raise SemanticError(
                        f"Perbandingan '{node.op}': tipe '{lt}' lan '{rt}' ora cocog."
                    )
                return TYPE_BOOL

            if node.op in logic_ops:
                return TYPE_BOOL

            return TYPE_UNKNOWN

        elif isinstance(node, OperasiUnerNode):
            ot = self.analyze(node.operand)
            if node.op == "dudu":
                return TYPE_BOOL
            if node.op == "-":
                if ot == TYPE_TEKS:
                    raise SemanticError("Operator '-' ora bisa kanggo tipe teks.")
                return TYPE_ANGKA
            return TYPE_UNKNOWN

        return TYPE_UNKNOWN


# ─────────────────────────────────────────────────────────────────────────────
#  HELPER
# ─────────────────────────────────────────────────────────────────────────────
def analyze_source(source: str):
    lexer  = Lexer(source)
    tokens = lexer.tokenize()
    parser = Parser(tokens)
    tree   = parser.parse()

    analyzer = SemanticAnalyzer()
    analyzer.analyze(tree)
    return analyzer.symbol_table


# ─────────────────────────────────────────────────────────────────────────────
#  STANDALONE TEST — 3 skenario
# ─────────────────────────────────────────────────────────────────────────────
if __name__ == "__main__":
    print("=" * 55)
    print("  BASAKU SEMANTIC ANALYZER — Tiga Skenario")
    print("=" * 55)

    # ── Skenario 1: Program benar ────────────────────────────────────────────
    src1 = """umur = 20
lamun umur >= 18:
    tulis "Wis diwasa"
yen_ora:
    tulis "Isih cilik"
"""
    print("\n[Skenario 1] Program sing bener:")
    print(src1)
    try:
        tabel = analyze_source(src1)
        print("✅ Analisis semantik: LULUS")
        print("Tabel simbol:", tabel)
    except Exception as e:
        print(f"❌ Error: {e}")

    # ── Skenario 2: Variabel belum dideklarasi ───────────────────────────────
    src2 = """tulis nilai
"""
    print("\n[Skenario 2] Variabel durung dideklarasi:")
    print(src2)
    try:
        tabel = analyze_source(src2)
        print("✅ Analisis semantik: LULUS")
    except Exception as e:
        print(f"❌ Error ketemu: {e}")

    # ── Skenario 3: Tipe data tidak cocok ───────────────────────────────────
    src3 = """jeneng = "Daffa"
umur = 21
gabung = jeneng + umur
"""
    print("\n[Skenario 3] Campur teks + angka:")
    print(src3)
    try:
        tabel = analyze_source(src3)
        print("✅ Analisis semantik: LULUS")
    except Exception as e:
        print(f"❌ Error ketemu: {e}")
