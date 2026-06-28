# main.py
# BasaKu Compiler — Program Utama (Full Pipeline)
# Daffa Ardinsyah Putra | NIM: 231011400935
# Teknik Informatika — Universitas Pamulang
#
# Penggunaan:
#   python main.py <file.basaku>
#   python main.py contoh_program/contoh1_percabangan.basaku

import sys
import os

from lexer          import Lexer
from parser         import Parser
from semantic       import SemanticAnalyzer
from optimizer      import fold
from code_generator import CodeGenerator
from visual         import print_tree


DIVIDER = "=" * 56


def header(title):
    print(f"\n{DIVIDER}")
    print(f"  {title}")
    print(DIVIDER)


def compile_and_run(source: str, filename: str = "<stdin>"):
    print(f"\n{'#' * 56}")
    print(f"  BasaKu Compiler — {filename}")
    print(f"{'#' * 56}")

    # ── Tahap 1: Lexer ────────────────────────────────────────────────────────
    header("TAHAP 1 — LEXER (Tokenisasi)")
    lexer  = Lexer(source)
    tokens = lexer.tokenize()
    for tok in tokens:
        print(" ", tok)

    # ── Tahap 2: Parser ───────────────────────────────────────────────────────
    header("TAHAP 2 — PARSER (AST Mentah)")
    parser = Parser(tokens)
    tree   = parser.parse()
    for stmt in tree.statements:
        print(" ", stmt)

    # ── Tahap 3: AST Visual ───────────────────────────────────────────────────
    header("TAHAP 3 — AST TREE (Visual)")
    print_tree(tree)

    # ── Tahap 4: Semantic Analysis ────────────────────────────────────────────
    header("TAHAP 4 — ANALISIS SEMANTIK")
    analyzer = SemanticAnalyzer()
    try:
        analyzer.analyze(tree)
        print("✅  Analisis semantik: LULUS")
        print(f"    Tabel simbol: {analyzer.symbol_table}")
    except Exception as e:
        print(f"❌  Galat semantik: {e}")
        return

    # ── Tahap 5: Optimizer ────────────────────────────────────────────────────
    header("TAHAP 5 — OPTIMASI KODE (Constant Folding)")
    optimized = fold(tree)
    for stmt in optimized.statements:
        print(" ", stmt)

    # ── Tahap 6: Code Generator ───────────────────────────────────────────────
    header("TAHAP 6 — CODE GENERATOR (Python)")
    gen     = CodeGenerator()
    py_code = gen.generate(optimized)
    print(py_code)

    # ── Tahap 7: Eksekusi ─────────────────────────────────────────────────────
    header("TAHAP 7 — EKSEKUSI KODE PYTHON")
    exec(py_code, {})

    print(f"\n{'#' * 56}\n")


# ─────────────────────────────────────────────────────────────────────────────
#  ENTRY POINT
# ─────────────────────────────────────────────────────────────────────────────
if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Penggunaan: python main.py <file.basaku>")
        print("Contoh   : python main.py contoh_program/contoh1_percabangan.basaku")
        sys.exit(1)

    filepath = sys.argv[1]
    if not os.path.exists(filepath):
        print(f"File '{filepath}' ora ditemoni.")
        sys.exit(1)

    with open(filepath, "r", encoding="utf-8") as f:
        source = f.read()

    compile_and_run(source, os.path.basename(filepath))
