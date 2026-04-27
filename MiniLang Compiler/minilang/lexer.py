from .constants import DIGITS, LETTERS, LETTERS_DIGITS
from .tokens import *
from .errors import IllegalCharError
from .position import Position

class Lexer:
    def __init__(self, text):
        self.text = text 
        self.pos = Position(-1, 0, -1)
        self.current_char = None
        self.advance() 

    def advance(self):
        self.pos.advance(self.current_char)

        if self.pos.idx < len(self.text):
            self.current_char = self.text[self.pos.idx]
        else:
            self.current_char = None # aici e parcurgerea propriu-zisa, advance muta lexerul la urm caracter din codul sursa

    def peek(self):
        next_index = self.pos.idx + 1

        if next_index < len(self.text):
            return self.text[next_index]

        return None

    def make_tokens(self): # aici se imparte codul in tokens
        tokens = []

        while self.current_char is not None:

            if self.current_char in ' \t\n':
                self.advance()

            elif self.current_char in DIGITS:
                tokens.append(self.make_number())

            elif self.current_char in LETTERS:
                tokens.append(self.make_identifier())

            elif self.current_char == '+':
                tokens.append(Token(TT_PLUS))
                self.advance()

            elif self.current_char == '-':
                tokens.append(Token(TT_MINUS))
                self.advance()

            elif self.current_char == '*':
                tokens.append(Token(TT_MUL))
                self.advance()

            elif self.current_char == '/':
                tokens.append(Token(TT_DIV))
                self.advance()

            elif self.current_char == '%':
                tokens.append(Token(TT_MOD))
                self.advance()

            elif self.current_char == '(':
                tokens.append(Token(TT_LPAREN))
                self.advance()

            elif self.current_char == ')':
                tokens.append(Token(TT_RPAREN))
                self.advance()

            elif self.current_char == '{':
                tokens.append(Token(TT_LBRACE))
                self.advance()

            elif self.current_char == '}':
                tokens.append(Token(TT_RBRACE))
                self.advance()

            elif self.current_char == ';':
                tokens.append(Token(TT_SEMI))
                self.advance()

            elif self.current_char == '=':
                tokens.append(self.make_equals())

            elif self.current_char == '!':
                tokens.append(self.make_not_equals())

            elif self.current_char == '<':
                tokens.append(self.make_less_than())

            elif self.current_char == '>':
                tokens.append(self.make_greater_than())

            elif self.current_char == '&':
                token, error = self.make_and()

                if error:
                    return [], error

                tokens.append(token)

            elif self.current_char == '|':
                token, error = self.make_or()

                if error:
                    return [], error

                tokens.append(token)

            else:
                pos_start = self.pos.copy()
                char = self.current_char
                self.advance()
                return [], IllegalCharError(pos_start, self.pos, "'" + char + "'")

        return tokens, None

    def make_number(self):
        num_str = '' 
        dot_count = 0  

        while self.current_char is not None and self.current_char in DIGITS + '.': 
            if self.current_char == '.':
                if dot_count == 1: 
                    break 

                dot_count += 1 
                num_str += '.'
            else:
                num_str += self.current_char 

            self.advance() 


        if dot_count == 0:
            return Token(TT_INT_VALUE, int(num_str))
        else:
            return Token(TT_FLOAT_VALUE, float(num_str))

    def make_identifier(self):
        id_str = ''
        while self.current_char is not None and self.current_char in LETTERS_DIGITS:
            id_str += self.current_char
            self.advance()

        if id_str in KEYWORDS: 
            token_type = KEYWORDS[id_str]


            if id_str == 'true':
                return Token(token_type, True)

            if id_str == 'false':
                return Token(token_type, False)

            return Token(token_type)

        return Token(TT_IDENTIFIER, id_str)

    def make_equals(self):
        self.advance()

        if self.current_char == '=':
            self.advance()
            return Token(TT_EE)

        return Token(TT_EQ)

    def make_not_equals(self):
        self.advance()

        if self.current_char == '=':
            self.advance()
            return Token(TT_NE)

        return Token(TT_NOT)

    def make_less_than(self):
        self.advance()

        if self.current_char == '=':
            self.advance()
            return Token(TT_LTE)

        return Token(TT_LT)

    def make_greater_than(self):
        self.advance()

        if self.current_char == '=':
            self.advance()
            return Token(TT_GTE)

        return Token(TT_GT)

    def make_and(self):
        pos_start = self.pos.copy()
        self.advance()

        if self.current_char == '&':
            self.advance()
            return Token(TT_AND), None

        return None, IllegalCharError(pos_start, self.pos, "'&'")

    def make_or(self):
        pos_start = self.pos.copy()
        self.advance()

        if self.current_char == '|':
            self.advance()
            return Token(TT_OR), None

        return None, IllegalCharError(pos_start, self.pos, "'|'")