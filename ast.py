# ast.py
# BasaKu Compiler — Abstract Syntax Tree Node Definitions
# Daffa Ardinsyah Putra | NIM: 231011400935
# Teknik Informatika — Universitas Pamulang

# ─────────────────────────────────────────────
#  EXPRESSION NODES (nilai / ekspresi)
# ─────────────────────────────────────────────

class AngkaNode:
    """Node untuk literal angka (integer / float)."""
    def __init__(self, value):
        self.value = value

    def __repr__(self):
        return f"AngkaNode({self.value})"


class TeksNode:
    """Node untuk literal teks / string."""
    def __init__(self, value):
        self.value = value

    def __repr__(self):
        return f"TeksNode({repr(self.value)})"


class BoolNode:
    """Node untuk literal boolean: bener (True) / salah (False)."""
    def __init__(self, value):
        self.value = value  # True or False

    def __repr__(self):
        return f"BoolNode({'bener' if self.value else 'salah'})"


class VariabelNode:
    """Node untuk pemanggilan variabel."""
    def __init__(self, name):
        self.name = name

    def __repr__(self):
        return f"VariabelNode({self.name})"


class OperasiBinerNode:
    """Node untuk operasi dua operand: +, -, *, /, ==, !=, <, >, <=, >=, lan, utawa."""
    def __init__(self, left, op, right):
        self.left  = left
        self.op    = op
        self.right = right

    def __repr__(self):
        return f"OperasiBinerNode({self.left} {self.op} {self.right})"


class OperasiUnerNode:
    """Node untuk operasi satu operand: dudu (not), - (negasi)."""
    def __init__(self, op, operand):
        self.op      = op
        self.operand = operand

    def __repr__(self):
        return f"OperasiUnerNode({self.op} {self.operand})"


# ─────────────────────────────────────────────
#  STATEMENT NODES (perintah / instruksi)
# ─────────────────────────────────────────────

class AssignmentNode:
    """Node untuk assignment variabel: nama = ekspresi."""
    def __init__(self, name, value):
        self.name  = name
        self.value = value

    def __repr__(self):
        return f"AssignmentNode({self.name} = {self.value})"


class TulisNode:
    """Node untuk perintah cetak / tulis (print)."""
    def __init__(self, value):
        self.value = value

    def __repr__(self):
        return f"TulisNode({self.value})"


class LamunNode:
    """Node untuk percabangan: lamun (if) ... yen_ora (else) ..."""
    def __init__(self, condition, if_body, else_body=None):
        self.condition = condition
        self.if_body   = if_body    # list of statements
        self.else_body = else_body  # list of statements or None

    def __repr__(self):
        return f"LamunNode(condition={self.condition}, if={self.if_body}, else={self.else_body})"


class SakjekeNode:
    """Node untuk perulangan: sakjeke (while) ... ."""
    def __init__(self, condition, body):
        self.condition = condition
        self.body      = body  # list of statements

    def __repr__(self):
        return f"SakjekeNode(condition={self.condition}, body={self.body})"


class ProgramNode:
    """Root node — menyimpan seluruh daftar statement program."""
    def __init__(self, statements):
        self.statements = statements

    def __repr__(self):
        lines = "\n  ".join(repr(s) for s in self.statements)
        return f"ProgramNode(\n  {lines}\n)"
