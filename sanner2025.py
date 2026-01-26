from dataclasses import dataclass
from typing import List, Optional, Tuple
import sys
import os


@dataclass
class Token:
    type: str
    value: str
    line: int


def create_token(type_name, value, line_num):
    return Token(type_name, value, line_num)


keywords = {
    'programme': 'keyword', 'constante': 'keyword',
    'variable': 'keyword', 'entier': 'keyword',
    'reel': 'keyword', 'debut': 'keyword', 'fin': 'keyword',
    'ou': 'keyword', 'div': 'keyword', 'mod': 'keyword',
    'et': 'keyword', 'si': 'keyword', 'alors': 'keyword',
    'sinon': 'keyword', 'tantque': 'keyword',
    'faire': 'keyword', 'repeter': 'keyword',
    'jusqua': 'keyword', 'pour': 'keyword',
    'allantde': 'keyword', 'a': 'keyword', 'pas': 'keyword'
}

single_symbols = '.,;+-*/()[]'


def is_letter(char):
    return 'a' <= char.lower() <= 'z'


def is_digit(char):
    return char.isdigit()


def scanner2025(source_code: str) -> Tuple[List[Token], List[str], List[str]]:
    tokens: List[Token] = []
    symbols: List[str] = []
    errors: List[str] = []
    i = 0
    line = 1

    while i < len(source_code):
        char = source_code[i]
        start_i = i
        # space
        if char.isspace():
            if char == '\n':
                line += 1
            i += 1
            continue
        # identifier or keyword
        elif is_letter(char):
            i += 1
            while i < len(source_code) and (is_letter(source_code[i]) or is_digit(source_code[i])):
                i += 1
            value = source_code[start_i:i]
            token_type = keywords.get(value.lower(), 'identifier')
            tokens.append(create_token(token_type, value, line))
            if token_type == 'identifier' and value not in symbols:
                symbols.append(value)
        # number
        elif is_digit(char):
            i += 1
            # Integer part
            while i < len(source_code) and is_digit(source_code[i]):
                i += 1
            # Fractional part
            if i < len(source_code) and source_code[i] == '.':
                i += 1
                while i < len(source_code) and is_digit(source_code[i]):
                    i += 1
            value = source_code[start_i:i]
            tokens.append(create_token('number', value, line))
        # symbols
        elif char in ':=<>':
            i += 1
            value = char
            next_char = source_code[i] if i < len(source_code) else ''

            if (char == ':' and next_char == '=') or \
                    (char == '<' and next_char in ('=', '>')) or \
                    (char == '>' and next_char == '='):
                value = source_code[start_i:i + 1]
                i += 1
                tokens.append(create_token('symbol', value, line))
            else:
                tokens.append(create_token('symbol', char, line))
        # symbols
        elif char in single_symbols:
            i += 1
            tokens.append(create_token('symbol', char, line))
        # Error
        else:
            errors.append(f"Lexical Error : unexpected character '{char}' at line {line}")
            i += 1

    return tokens, symbols, errors


class Parser2025:
    def __init__(self, tokens: List[Token]):
        self.tokens = tokens
        self.pos = 0
        self.rules: List[str] = []
        self.errors: List[str] = []

    def current(self) -> Optional[Token]:
        if self.pos < len(self.tokens):
            return self.tokens[self.pos]
        return None

    def match_keyword(self, keyword: str) -> bool:
        tok = self.current()
        if tok and tok.type == 'keyword' and tok.value.lower() == keyword:
            self.pos += 1
            return True
        self.errors.append(self._error(f"keyword '{keyword}'", tok))
        return False

    def match_symbol(self, symbol: str) -> bool:
        tok = self.current()
        if tok and tok.type == 'symbol' and tok.value == symbol:
            self.pos += 1
            return True
        self.errors.append(self._error(f"symbol '{symbol}'", tok))
        return False

    def match_identifier(self) -> Optional[str]:
        tok = self.current()
        if tok and tok.type == 'identifier':
            self.pos += 1
            return tok.value
        self.errors.append(self._error("identifier", tok))
        return None

    def match_number_or_identifier(self) -> bool:
        tok = self.current()
        if tok and (tok.type == 'number' or tok.type == 'identifier'):
            self.pos += 1
            return True
        self.errors.append(self._error("number or identifier", tok))
        return False

    def _error(self, expected: str, tok: Optional[Token]) -> str:
        if tok:
            return f"Syntax Error: expected {expected} at line {tok.line}, found '{tok.value}'"
        return f"Syntax Error: expected {expected} but reached end of input"

    def accept(self):
        self.rules.append(f"Accept: {self.current()}")
        self.pos += 1

    # Grammar parsing functions
    def parse(self):
        self.programme_pascal()
        if self.current() is not None:
            self.errors.append(self._error("end of input", self.current()))
        return self.rules, self.errors

    def programme_pascal(self):
        self.rules.append("<ProgrammePascal>")
        self.match_keyword('programme')
        self.nom_programme()
        self.match_symbol(';')
        self.corps()
        self.match_symbol('.')

    def corps(self):
        self.rules.append("<Corps>")
        if self.current() and self.current().type == 'keyword' and self.current().value.lower() == 'constante':
            self.partie_definition_constante()
        if self.current() and self.current().type == 'keyword' and self.current().value.lower() == 'variable':
            self.partie_definition_variable()
        self.instr_comp()

    def partie_definition_constante(self):
        self.rules.append("<PartieDefinitionConstante>")
        self.match_keyword('constante')
        self.definition_constante()
        while self.current() and self.current().type == 'identifier':
            self.definition_constante()

    def definition_constante(self):
        self.rules.append("<DefinitionConstante>")
        self.nom_constante()
        self.match_symbol('=')
        self.constante()
        self.match_symbol(';')

    def partie_definition_variable(self):
        self.rules.append("<PartieDefinitionVariable>")
        self.match_keyword('variable')
        self.definition_variable()
        while self.current() and self.current().type == 'identifier':
            self.definition_variable()

    def definition_variable(self):
        self.rules.append("<DefinitionVariable>")
        self.groupe_variable()
        self.match_symbol(';')

    def groupe_variable(self):
        self.rules.append("<GroupeVariable>")
        self.nom_variable()
        while self.current() and self.current().type == 'symbol' and self.current().value == ',':
            self.pos += 1
            self.nom_variable()
        self.match_symbol(':')
        self.nom_type()

    def nom_variable(self):
        self.rules.append("<NomVariable>")
        self.nom()

    def nom(self):
        self.rules.append("<Nom>")
        self.match_identifier()

    def nom_type(self):
        self.rules.append("<NomType>")
        if not (self.match_keyword('entier') or self.match_keyword('reel')):
            tok = self.current()
            self.errors.append(self._error("type entier/reel", tok))
            if tok:
                self.pos += 1

    def nom_constante(self):
        self.rules.append("<NomConstante>")
        self.nom()

    def constante(self):
        self.rules.append("<Constante>")
        tok = self.current()
        if tok and tok.type == 'number':
            self.pos += 1
        elif tok and tok.type == 'identifier':
            self.pos += 1
        else:
            self.errors.append(self._error("constante", tok))
            if tok:
                self.pos += 1

    def nom_programme(self):
        self.rules.append("<NomProgramme>")
        self.nom()

    def instr_comp(self):
        self.rules.append("<InstrComp>")
        self.match_keyword('debut')
        self.instruction()
        while self.current() and self.current().type == 'symbol' and self.current().value == ';':
            self.pos += 1
            self.instruction()
        self.match_keyword('fin')

    def instruction(self):
        self.rules.append("<Instruction>")
        tok = self.current()
        if tok is None:
            self.errors.append(self._error("instruction", tok))
            return
        if tok.type == 'identifier':
            self.instruction_affectation()
        elif tok.type == 'keyword' and tok.value.lower() == 'si':
            self.instruction_si()
        elif tok.type == 'keyword' and tok.value.lower() == 'tantque':
            self.instruction_tantque()
        elif tok.type == 'keyword' and tok.value.lower() == 'repeter':
            self.instruction_repeter()
        elif tok.type == 'keyword' and tok.value.lower() == 'pour':
            self.instruction_pour()
        elif tok.type == 'keyword' and tok.value.lower() == 'debut':
            self.instr_comp()
        else:
            self.rules.append("<Vide>")

    def instruction_affectation(self):
        self.rules.append("<InstructionAffectation>")
        self.nom_variable()
        self.match_symbol(':=')
        self.expression()

    def expression(self):
        self.rules.append("<Expression>")
        self.expression_simple()
        tok = self.current()
        if tok and tok.type == 'symbol' and tok.value in ('<', '>', '=', '<=', '>=', '<>'):
            self.pos += 1
            self.expression_simple()

    def expression_simple(self):
        self.rules.append("<ExpressionSimple>")
        tok = self.current()
        if tok and tok.type == 'symbol' and tok.value in ('+', '-'):
            self.pos += 1
        self.terme()
        while True:
            tok = self.current()
            if tok and ((tok.type == 'symbol' and tok.value in ('+', '-')) or (tok.type == 'keyword' and tok.value.lower() == 'ou')):
                self.pos += 1
                self.terme()
            else:
                break

    def terme(self):
        self.rules.append("<Terme>")
        self.facteur()
        while True:
            tok = self.current()
            if tok and ((tok.type == 'symbol' and tok.value == '*') or (tok.type == 'symbol' and tok.value == '/') or (tok.type == 'keyword' and tok.value.lower() in ('div', 'mod', 'et'))):
                self.pos += 1
                self.facteur()
            else:
                break

    def facteur(self):
        self.rules.append("<Facteur>")
        tok = self.current()
        if tok is None:
            self.errors.append(self._error("facteur", tok))
            return
        if tok.type in ('number', 'identifier'):
            self.pos += 1
        elif tok.type == 'symbol' and tok.value == '(':
            self.pos += 1
            self.expression()
            self.match_symbol(')')
        else:
            self.errors.append(self._error("facteur", tok))
            self.pos += 1

    def instruction_si(self):
        self.rules.append("<InstructionSi>")
        self.match_keyword('si')
        self.expression()
        self.match_keyword('alors')
        self.instruction()
        if self.current() and self.current().type == 'keyword' and self.current().value.lower() == 'sinon':
            self.pos += 1
            self.instruction()

    def instruction_tantque(self):
        self.rules.append("<InstructionTantque>")
        self.match_keyword('tantque')
        self.expression()
        self.match_keyword('faire')
        self.instruction()

    def instruction_repeter(self):
        self.rules.append("<InstructionRepeter>")
        self.match_keyword('repeter')
        self.instruction()
        self.match_keyword('jusqua')
        self.expression()

    def instruction_pour(self):
        self.rules.append("<InstructionPour>")
        self.match_keyword('pour')
        self.nom_variable()
        self.match_keyword('allantde')
        self.constante()
        self.match_keyword('a')
        self.constante()
        if self.current() and self.current().type == 'keyword' and self.current().value.lower() == 'pas':
            self.pos += 1
            self.constante()
        self.match_keyword('faire')
        self.instruction()


def write_tokens(tokens: List[Token], path: str):
    with open(path, 'w', encoding='utf-8') as f:
        for t in tokens:
            f.write(f"{t.type},{t.value},{t.line}\n")


def write_rules(rules: List[str], path: str):
    with open(path, 'w', encoding='utf-8') as f:
        for r in rules:
            f.write(r + "\n")


def display_tokens(tokens: List[Token]):
    print("\n      --- TOKEN SEQUENCE ---")
    print(f"{'TYPE':<12} | {'VALUE':<15} | {'LINE':<5}")
    print("-" * 40)
    for t in tokens:
        print(f"{t.type:<12} | {t.value:<15} | {t.line:<5}")


def display_symbols(symbols: List[str]):
    print("\n      --- SYMBOL TABLE ---")
    for s in symbols:
        print(f"- {s}")


def display_errors(errors: List[str], header: str):
    if not errors:
        print(f"\n{header}: none")
        return
    print(f"\n{header}:")
    for e in errors:
        print(f"- {e}")


def main():
    source_path = sys.argv[1] if len(sys.argv) > 1 else None
    if source_path and os.path.exists(source_path):
        with open(source_path, 'r', encoding='utf-8') as f:
            source_code = f.read()
    else:
        source_code = """
programme Calcul;
variable total, count : entier;
debut
   total := 10 + count;
   si total >= 50 alors
   fin.
"""
    tokens, symbols, scan_errors = scanner2025(source_code)
    write_tokens(tokens, "TOKEN")
    display_tokens(tokens)
    display_symbols(symbols)
    display_errors(scan_errors, "Scanner errors")

    parser = Parser2025(tokens)
    rules, parse_errors = parser.parse()
    write_rules(rules, "RULE")
    print("\n      --- RULE SEQUENCE ---")
    for r in rules:
        print(r)
    display_errors(parse_errors, "Parser errors")


if __name__ == "__main__":
    main()
