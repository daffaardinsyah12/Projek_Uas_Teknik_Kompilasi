# GRAMMAR.md
# BasaKu — Dokumentasi Grammar / Tata Bahasa
# Daffa Ardinsyah Putra | NIM: 231011400935

## Tabel Kata Kunci (Keywords)

| BasaKu     | Padanan Python | Arti (Jawa)       |
|------------|----------------|-------------------|
| `lamun`    | `if`           | jika / lamun      |
| `yen_ora`  | `else`         | jika tidak / yen ora |
| `sakjeke`  | `while`        | selama / sakjeke  |
| `tulis`    | `print`        | cetak / tulis     |
| `bener`    | `True`         | benar / bener     |
| `salah`    | `False`        | salah             |
| `lan`      | `and`          | dan / lan         |
| `utawa`    | `or`           | atau / utawa      |
| `dudu`     | `not`          | bukan / dudu      |

## Operator

| Simbol | Fungsi              |
|--------|---------------------|
| `+`    | Penjumlahan         |
| `-`    | Pengurangan         |
| `*`    | Perkalian           |
| `/`    | Pembagian           |
| `==`   | Sama dengan         |
| `!=`   | Tidak sama dengan   |
| `<`    | Lebih kecil         |
| `>`    | Lebih besar         |
| `<=`   | Lebih kecil / sama  |
| `>=`   | Lebih besar / sama  |
| `=`    | Assignment          |

## Tipe Data

| Tipe    | Contoh              |
|---------|---------------------|
| angka   | `20`, `3.14`        |
| teks    | `"Sugeng rawuh"`    |
| boolean | `bener`, `salah`    |

## Notasi BNF (Backus-Naur Form)

```
<program>    ::= <statement>*

<statement>  ::= <assignment>
               | <tulis>
               | <lamun>
               | <sakjeke>

<assignment> ::= IDENTIFIER "=" <expression> NEWLINE

<tulis>      ::= "tulis" <expression> NEWLINE

<lamun>      ::= "lamun" <expression> ":" NEWLINE INDENT <statement>+ DEDENT
                 ["yen_ora" ":" NEWLINE INDENT <statement>+ DEDENT]

<sakjeke>    ::= "sakjeke" <expression> ":" NEWLINE INDENT <statement>+ DEDENT

<expression> ::= <logical_or>

<logical_or> ::= <logical_and> ("utawa" <logical_and>)*

<logical_and>::= <comparison> ("lan" <comparison>)*

<comparison> ::= <additive> (("==" | "!=" | "<" | ">" | "<=" | ">=") <additive>)*

<additive>   ::= <multiplicative> (("+" | "-") <multiplicative>)*

<multiplicative>::= <unary> (("*" | "/") <unary>)*

<unary>      ::= "dudu" <unary>
               | "-" <unary>
               | <factor>

<factor>     ::= ANGKA
               | TEKS
               | "bener"
               | "salah"
               | IDENTIFIER
               | "(" <expression> ")"
```

## Catatan Struktur

- Indentasi menggunakan **spasi 4** (sama seperti Python).
- Tidak ada kurung kurawal `{}` — blok kode ditandai oleh INDENT/DEDENT.
- Komentar diawali dengan `#`.
