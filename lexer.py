# lexer.py
# BasaKu Compiler — Lexer (Pamilah / Tokenizer)
# Daffa Ardinsyah Putra | NIM: 231011400935
# Teknik Informatika — Universitas Pamulang

# ─────────────────────────────────────────────────────────────────────────────
#  TOKEN TYPES
# ─────────────────────────────────────────────────────────────────────────────
TT_ANGKA        = "ANGKA"
TT_TEKS         = "TEKS"
TT_IDENTIFIER   = "IDENTIFIER"
TT_ASSIGN       = "ASSIGN"          # =
TT_PLUS         = "PLUS"            # +
TT_MINUS        = "MINUS"           # -
TT_KALI         = "KALI"            # *
TT_BAGI         = "BAGI"            # /
TT_EQ           = "EQ"              # ==
TT_NEQ          = "NEQ"             # !=
TT_LT           = "LT"              # <
TT_GT           = "GT"              # >
TT_LTE          = "LTE"             # <=
TT_GTE          = "GTE"             # >=
TT_LPAREN       = "LPAREN"          # (
TT_RPAREN       = "RPAREN"          # )
TT_COLON        = "COLON"           # :
TT_NEWLINE      = "NEWLINE"
TT_INDENT       = "INDENT"
TT_DEDENT       = "DEDENT"
TT_EOF          = "EOF"

# Keywords Bahasa Jawa
TT_LAMUN        = "LAMUN"           # if
TT_YEN_ORA      = "YEN_ORA"         # else
TT_SAKJEKE      = "SAKJEKE"         # while
TT_TULIS        = "TULIS"           # print
TT_BENER        = "BENER"           # True
TT_SALAH        = "SALAH"           # False
TT_LAN          = "LAN"             # and
TT_UTAWA        = "UTAWA"           # or
TT_DUDU         = "DUDU"            # not

KEYWORDS = {
    "lamun"  : TT_LAMUN,
    "yen_ora": TT_YEN_ORA,
    "sakjeke": TT_SAKJEKE,
    "tulis"  : TT_TULIS,
    "bener"  : TT_BENER,
    "salah"  : TT_SALAH,
    "lan"    : TT_LAN,
    "utawa"  : TT_UTAWA,
    "dudu"   : TT_DUDU,
}


# ─────────────────────────────────────────────────────────────────────────────
#  TOKEN CLASS
# ─────────────────────────────────────────────────────────────────────────────
class Token:
    def __init__(self, type_, value=None):
        self.type  = type_
        self.value = value

    def __repr__(self):
        if self.value is not None:
            return f"Token({self.type}, {repr(self.value)})"
        return f"Token({self.type})"


# ─────────────────────────────────────────────────────────────────────────────
#  LEXER CLASS
# ─────────────────────────────────────────────────────────────────────────────
class Lexer:
    def __init__(self, source: str):
        self.source  = source
        self.pos     = 0
        self.tokens  = []
        self.indent_stack = [0]

    # ── helpers ──────────────────────────────────────────────────────────────
    def current(self):
        return self.source[self.pos] if self.pos < len(self.source) else None

    def advance(self):
        ch = self.source[self.pos]
        self.pos += 1
        return ch

    def peek(self, offset=1):
        idx = self.pos + offset
        return self.source[idx] if idx < len(self.source) else None

    # ── tokenize number ───────────────────────────────────────────────────────
    def read_number(self):
        result = ""
        while self.current() and (self.current().isdigit() or self.current() == "."):
            result += self.advance()
        value = float(result) if "." in result else int(result)
        return Token(TT_ANGKA, value)

    # ── tokenize string ───────────────────────────────────────────────────────
    def read_string(self):
        self.advance()  # skip opening "
        result = ""
        while self.current() and self.current() != '"':
            result += self.advance()
        self.advance()  # skip closing "
        return Token(TT_TEKS, result)

    # ── tokenize identifier / keyword ─────────────────────────────────────────
    def read_identifier(self):
        result = ""
        while self.current() and (self.current().isalnum() or self.current() == "_"):
            result += self.advance()
        tt = KEYWORDS.get(result, TT_IDENTIFIER)
        if tt == TT_BENER:
            return Token(TT_BENER, True)
        if tt == TT_SALAH:
            return Token(TT_SALAH, False)
        return Token(tt, result if tt == TT_IDENTIFIER else None)

    # ── handle indentation ────────────────────────────────────────────────────
    def handle_indent(self, level):
        current_indent = self.indent_stack[-1]
        if level > current_indent:
            self.indent_stack.append(level)
            self.tokens.append(Token(TT_INDENT))
        elif level < current_indent:
            while self.indent_stack[-1] > level:
                self.indent_stack.pop()
                self.tokens.append(Token(TT_DEDENT))

    # ── main tokenize ─────────────────────────────────────────────────────────
    def tokenize(self):
        lines = self.source.split("\n")
        for line in lines:
            if not line.strip() or line.strip().startswith("#"):
                continue  # skip blank lines and comments

            # count indentation
            stripped = line.lstrip(" ")
            indent_level = len(line) - len(stripped)
            self.handle_indent(indent_level)

            # tokenize content of the line
            self.pos = 0
            self.source_line = stripped
            self._tokenize_line(stripped)
            self.tokens.append(Token(TT_NEWLINE))

        # close any remaining indents
        while self.indent_stack[-1] > 0:
            self.indent_stack.pop()
            self.tokens.append(Token(TT_DEDENT))

        self.tokens.append(Token(TT_EOF))
        return self.tokens

    def _tokenize_line(self, line: str):
        pos = 0
        while pos < len(line):
            ch = line[pos]

            if ch == "#":
                break  # inline comment

            if ch == " ":
                pos += 1
                continue

            if ch.isdigit():
                result = ""
                while pos < len(line) and (line[pos].isdigit() or line[pos] == "."):
                    result += line[pos]; pos += 1
                value = float(result) if "." in result else int(result)
                self.tokens.append(Token(TT_ANGKA, value))
                continue

            if ch == '"':
                pos += 1  # skip "
                result = ""
                while pos < len(line) and line[pos] != '"':
                    result += line[pos]; pos += 1
                pos += 1  # skip closing "
                self.tokens.append(Token(TT_TEKS, result))
                continue

            if ch.isalpha() or ch == "_":
                result = ""
                while pos < len(line) and (line[pos].isalnum() or line[pos] == "_"):
                    result += line[pos]; pos += 1
                tt = KEYWORDS.get(result, TT_IDENTIFIER)
                if tt == TT_BENER:
                    self.tokens.append(Token(TT_BENER, True))
                elif tt == TT_SALAH:
                    self.tokens.append(Token(TT_SALAH, False))
                elif tt == TT_IDENTIFIER:
                    self.tokens.append(Token(TT_IDENTIFIER, result))
                else:
                    self.tokens.append(Token(tt))
                continue

            if ch == "=" and pos + 1 < len(line) and line[pos+1] == "=":
                self.tokens.append(Token(TT_EQ)); pos += 2; continue
            if ch == "!" and pos + 1 < len(line) and line[pos+1] == "=":
                self.tokens.append(Token(TT_NEQ)); pos += 2; continue
            if ch == "<" and pos + 1 < len(line) and line[pos+1] == "=":
                self.tokens.append(Token(TT_LTE)); pos += 2; continue
            if ch == ">" and pos + 1 < len(line) and line[pos+1] == "=":
                self.tokens.append(Token(TT_GTE)); pos += 2; continue
            if ch == "=":
                self.tokens.append(Token(TT_ASSIGN)); pos += 1; continue
            if ch == "<":
                self.tokens.append(Token(TT_LT)); pos += 1; continue
            if ch == ">":
                self.tokens.append(Token(TT_GT)); pos += 1; continue
            if ch == "+":
                self.tokens.append(Token(TT_PLUS)); pos += 1; continue
            if ch == "-":
                self.tokens.append(Token(TT_MINUS)); pos += 1; continue
            if ch == "*":
                self.tokens.append(Token(TT_KALI)); pos += 1; continue
            if ch == "/":
                self.tokens.append(Token(TT_BAGI)); pos += 1; continue
            if ch == "(":
                self.tokens.append(Token(TT_LPAREN)); pos += 1; continue
            if ch == ")":
                self.tokens.append(Token(TT_RPAREN)); pos += 1; continue
            if ch == ":":
                self.tokens.append(Token(TT_COLON)); pos += 1; continue

            pos += 1  # skip unknown character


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
    print("=== BASAKU LEXER — Hasil Tokenisasi ===\n")
    print("Kode sumber:")
    print(sample)
    print("Hasil token:")
    lexer  = Lexer(sample)
    tokens = lexer.tokenize()
    for tok in tokens:
        print(" ", tok)
