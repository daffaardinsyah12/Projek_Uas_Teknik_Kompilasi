# parser.py
# BasaKu Compiler — Parser (Panyusun / Recursive Descent)
# Daffa Ardinsyah Putra | NIM: 231011400935
# Teknik Informatika — Universitas Pamulang

from lexer import (
    Lexer, Token,
    TT_ANGKA, TT_TEKS, TT_IDENTIFIER, TT_ASSIGN, TT_PLUS, TT_MINUS,
    TT_KALI, TT_BAGI, TT_EQ, TT_NEQ, TT_LT, TT_GT, TT_LTE, TT_GTE,
    TT_LPAREN, TT_RPAREN, TT_COLON, TT_NEWLINE, TT_INDENT, TT_DEDENT,
    TT_EOF, TT_LAMUN, TT_YEN_ORA, TT_SAKJEKE, TT_TULIS,
    TT_BENER, TT_SALAH, TT_LAN, TT_UTAWA, TT_DUDU,
)
from ast import (
    ProgramNode, AssignmentNode, TulisNode, LamunNode, SakjekeNode,
    AngkaNode, TeksNode, BoolNode, VariabelNode,
    OperasiBinerNode, OperasiUnerNode,
)


class ParseError(Exception):
    pass


class Parser:
    def __init__(self, tokens):
        self.tokens = tokens
        self.pos    = 0

    # ── helpers ──────────────────────────────────────────────────────────────
    def current(self):
        return self.tokens[self.pos]

    def advance(self):
        tok = self.tokens[self.pos]
        if self.pos < len(self.tokens) - 1:
            self.pos += 1
        return tok

    def expect(self, tt):
        tok = self.current()
        if tok.type != tt:
            raise ParseError(f"Pangarep '{tt}' nanging ketemu '{tok.type}'")
        return self.advance()

    def skip_newlines(self):
        while self.current().type == TT_NEWLINE:
            self.advance()

    def match(self, *types):
        return self.current().type in types

    # ── grammar rules ─────────────────────────────────────────────────────────

    def parse(self):
        self.skip_newlines()
        statements = self.parse_statement_list()
        return ProgramNode(statements)

    def parse_statement_list(self):
        stmts = []
        while self.current().type not in (TT_EOF, TT_DEDENT):
            self.skip_newlines()
            if self.current().type in (TT_EOF, TT_DEDENT):
                break
            stmts.append(self.parse_statement())
            self.skip_newlines()
        return stmts

    def parse_statement(self):
        tok = self.current()

        if tok.type == TT_IDENTIFIER and self.tokens[self.pos + 1].type == TT_ASSIGN:
            return self.parse_assignment()
        elif tok.type == TT_TULIS:
            return self.parse_tulis()
        elif tok.type == TT_LAMUN:
            return self.parse_lamun()
        elif tok.type == TT_SAKJEKE:
            return self.parse_sakjeke()
        else:
            raise ParseError(f"Statement ora dikenali: {tok}")

    def parse_assignment(self):
        name = self.expect(TT_IDENTIFIER).value
        self.expect(TT_ASSIGN)
        value = self.parse_expression()
        self.skip_newlines()
        return AssignmentNode(name, value)

    def parse_tulis(self):
        self.advance()  # consume 'tulis'
        value = self.parse_expression()
        self.skip_newlines()
        return TulisNode(value)

    def parse_lamun(self):
        self.advance()  # consume 'lamun'
        condition = self.parse_expression()
        self.expect(TT_COLON)
        self.skip_newlines()
        self.expect(TT_INDENT)
        if_body = self.parse_statement_list()
        self.expect(TT_DEDENT)
        self.skip_newlines()

        else_body = None
        if self.current().type == TT_YEN_ORA:
            self.advance()  # consume 'yen_ora'
            self.expect(TT_COLON)
            self.skip_newlines()
            self.expect(TT_INDENT)
            else_body = self.parse_statement_list()
            self.expect(TT_DEDENT)
            self.skip_newlines()

        return LamunNode(condition, if_body, else_body)

    def parse_sakjeke(self):
        self.advance()  # consume 'sakjeke'
        condition = self.parse_expression()
        self.expect(TT_COLON)
        self.skip_newlines()
        self.expect(TT_INDENT)
        body = self.parse_statement_list()
        self.expect(TT_DEDENT)
        self.skip_newlines()
        return SakjekeNode(condition, body)

    # ── expression hierarchy (presedensi operator) ────────────────────────────

    def parse_expression(self):
        return self.parse_logical_or()

    def parse_logical_or(self):
        left = self.parse_logical_and()
        while self.match(TT_UTAWA):
            op = self.advance().type
            right = self.parse_logical_and()
            left = OperasiBinerNode(left, "utawa", right)
        return left

    def parse_logical_and(self):
        left = self.parse_comparison()
        while self.match(TT_LAN):
            op = self.advance().type
            right = self.parse_comparison()
            left = OperasiBinerNode(left, "lan", right)
        return left

    def parse_comparison(self):
        left = self.parse_additive()
        while self.match(TT_EQ, TT_NEQ, TT_LT, TT_GT, TT_LTE, TT_GTE):
            op = self.advance().type
            right = self.parse_additive()
            left = OperasiBinerNode(left, op, right)
        return left

    def parse_additive(self):
        left = self.parse_multiplicative()
        while self.match(TT_PLUS, TT_MINUS):
            op = self.advance().type
            right = self.parse_multiplicative()
            left = OperasiBinerNode(left, op, right)
        return left

    def parse_multiplicative(self):
        left = self.parse_unary()
        while self.match(TT_KALI, TT_BAGI):
            op = self.advance().type
            right = self.parse_unary()
            left = OperasiBinerNode(left, op, right)
        return left

    def parse_unary(self):
        if self.match(TT_DUDU):
            self.advance()
            operand = self.parse_unary()
            return OperasiUnerNode("dudu", operand)
        if self.match(TT_MINUS):
            self.advance()
            operand = self.parse_unary()
            return OperasiUnerNode("-", operand)
        return self.parse_factor()

    def parse_factor(self):
        tok = self.current()

        if tok.type == TT_ANGKA:
            self.advance()
            return AngkaNode(tok.value)

        if tok.type == TT_TEKS:
            self.advance()
            return TeksNode(tok.value)

        if tok.type in (TT_BENER, TT_SALAH):
            self.advance()
            return BoolNode(tok.value)

        if tok.type == TT_IDENTIFIER:
            self.advance()
            return VariabelNode(tok.value)

        if tok.type == TT_LPAREN:
            self.advance()
            expr = self.parse_expression()
            self.expect(TT_RPAREN)
            return expr

        raise ParseError(f"Faktor ora dikenali: {tok}")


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
    print("=== BASAKU PARSER — Hasil AST ===\n")
    print("Kode sumber:")
    print(sample)

    lexer  = Lexer(sample)
    tokens = lexer.tokenize()
    parser = Parser(tokens)
    tree   = parser.parse()

    print("Hasil AST:")
    for stmt in tree.statements:
        print(" ", stmt)
