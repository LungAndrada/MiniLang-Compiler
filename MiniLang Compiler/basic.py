#Constants... le folosesc ca sa construiesc numere, cuvinte, sau litere cu cuvinte combinate

DIGITS = '0123456789'
LETTERS = 'abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ'
LETTERS_DIGITS = LETTERS + DIGITS 


#Error.. def defineste o functie, init e constructorul, self este obiectul curent, iar ceilalti sunt parametrii functiei, self.pos etc salveaza informatiile in obiect

class Error:
    def __init__(self, pos_start, pos_end, error_name, details):
        self.pos_start = pos_start
        self.pos_end = pos_end
        self.error_name = error_name
        self.details = details

    def as_string(self):
        return f'{self.error_name}: {self.details}'

#pt ca are (Error), practic mosteneste tot din clasa Error de sus, super apeleaza constructorul din clasa parinte Error
class IllegalCharError(Error):
    def __init__(self, pos_start, pos_end, details):
        super().__init__(pos_start, pos_end, 'Illegal Character', details)

class InvalidSyntaxError(Error):
    def __init__(self, pos_start, pos_end, details):
        super().__init__(pos_start, pos_end, 'Invalid Syntax', details)


#Tokens.... compilatorul cand vede x = 5 nu intelege, asa ca lexerul transforma in "cuvinte/text" caracterele, si se numesc TOKENS, adica denumire + val,

TT_INT_VALUE    = 'INT_VALUE'
TT_FLOAT_VALUE  = 'FLOAT_VALUE'
TT_BOOL_VALUE   = 'BOOL_VALUE'

TT_INT_TYPE     = 'INT_TYPE'
TT_FLOAT_TYPE   = 'FLOAT_TYPE'
TT_BOOL_TYPE    = 'BOOL_TYPE'

TT_IDENTIFIER   = 'IDENTIFIER'
TT_MINILANG     = 'MINILANG'

TT_PLUS         = 'PLUS'
TT_MINUS        = 'MINUS'
TT_MUL          = 'MUL'
TT_DIV          = 'DIV'
TT_MOD          = 'MOD'

TT_EQ           = 'EQ'
TT_EE           = 'EE'
TT_NE           = 'NE'
TT_LT           = 'LT'
TT_GT           = 'GT'
TT_LTE          = 'LTE'
TT_GTE          = 'GTE'

TT_AND          = 'AND'
TT_OR           = 'OR'
TT_NOT          = 'NOT'

TT_LPAREN       = 'LPAREN'
TT_RPAREN       = 'RPAREN'
TT_LBRACE       = 'LBRACE'
TT_RBRACE       = 'RBRACE'
TT_SEMI         = 'SEMI'

TT_IF           = 'IF'
TT_WHILE        = 'WHILE'
TT_PRINT        = 'PRINT'

#folosesc keywords pt ca unele cuvinte nu sunt variabil, spre ex print(x) nu trb sa fie recunoscut ca identifier, ci ca functie de afisare
KEYWORDS = {
    'minilang': TT_MINILANG,
    'int': TT_INT_TYPE,
    'float': TT_FLOAT_TYPE,
    'bool': TT_BOOL_TYPE,
    'if': TT_IF,
    'while': TT_WHILE,
    'print': TT_PRINT,
    'true': TT_BOOL_VALUE,
    'false': TT_BOOL_VALUE
}

# Position

class Position:
    def __init__(self, idx, ln, col):
        self.idx = idx
        self.ln = ln
        self.col = col

    def advance(self, current_char):
        self.idx += 1
        self.col += 1

        if current_char == '\n':
            self.ln += 1
            self.col = 0

        return self

    def copy(self):
        return Position(self.idx, self.ln, self.col)

#aici mi se creaza tokenul, spre ex am x = 5 si o sa il ia pe x, si o sa spuna ca e IDENTIFIER, dupa pe = dupa pe 5
class Token:
    def __init__(self, type_, value=None):
        self.type = type_
        self.value = value

    def __repr__(self):
        if self.value is not None:
            return f'{self.type}:{self.value}'
        return f'{self.type}'
    

# AST Nodes
class ProgramNode:
    def __init__(self, statements):
        self.statements = statements

    def __repr__(self):
        return f'Program({self.statements})'


class VarDeclarationNode:
    def __init__(self, type_token, name_token):
        self.type_token = type_token
        self.name_token = name_token

    def __repr__(self):
        return f'Declaration({self.type_token}, {self.name_token})'


class VarAssignNode:
    def __init__(self, name_token, value_node):
        self.name_token = name_token
        self.value_node = value_node

    def __repr__(self):
        return f'Assign({self.name_token}, {self.value_node})'


class PrintNode:
    def __init__(self, value_node):
        self.value_node = value_node

    def __repr__(self):
        return f'Print({self.value_node})'


class IfNode:
    def __init__(self, condition_node, body_node):
        self.condition_node = condition_node
        self.body_node = body_node

    def __repr__(self):
        return f'If({self.condition_node}, {self.body_node})'


class WhileNode:
    def __init__(self, condition_node, body_node):
        self.condition_node = condition_node
        self.body_node = body_node

    def __repr__(self):
        return f'While({self.condition_node}, {self.body_node})'


class NumberNode:
    def __init__(self, token):
        self.token = token

    def __repr__(self):
        return f'{self.token}'


class BoolNode:
    def __init__(self, token):
        self.token = token

    def __repr__(self):
        return f'{self.token}'


class VarAccessNode:
    def __init__(self, name_token):
        self.name_token = name_token

    def __repr__(self):
        return f'Var({self.name_token})'


class BinOpNode:
    def __init__(self, left_node, op_token, right_node):
        self.left_node = left_node
        self.op_token = op_token
        self.right_node = right_node

    def __repr__(self):
        return f'({self.left_node} {self.op_token} {self.right_node})'


class UnaryOpNode:
    def __init__(self, op_token, node):
        self.op_token = op_token
        self.node = node

    def __repr__(self):
        return f'({self.op_token} {self.node})'
#


# Lexer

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
            self.current_char = None

    def peek(self):
        next_index = self.pos.idx + 1

        if next_index < len(self.text):
            return self.text[next_index]

        return None

    def make_tokens(self):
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

    def make_number(self): # Definește funcția care citește un număr din codul sursă
        num_str = '' # Inițializează un string gol în care se va construi numărul citit
        dot_count = 0  # Numără câte puncte zecimale apar în număr

        while self.current_char is not None and self.current_char in DIGITS + '.': # Cât timp caracterul curent există și este cifră sau punct
            if self.current_char == '.': # Verifică dacă simbolul curent este punct zecimal
                if dot_count == 1: # Dacă deja am întâlnit un punct înainte
                    break # Ne oprim, pentru că un număr nu poate avea două puncte

                dot_count += 1 # Creștem numărul de puncte întâlnite
                num_str += '.' # Adăugăm punctul în stringul numărului
            else:# Dacă simbolul curent nu este punct
                num_str += self.current_char # Adăugăm cifra curentă în stringul numărului

            self.advance() # Trecem la următorul caracter din codul sursă


        if dot_count == 0:
            return Token(TT_INT_VALUE, int(num_str))
        else:
            return Token(TT_FLOAT_VALUE, float(num_str))

    def make_identifier(self):# Definește funcția care citește identificatori și cuvinte cheie
        id_str = ''# Inițializează un string gol pentru numele identificatorului

        while self.current_char is not None and self.current_char in LETTERS_DIGITS:# Cât timp caracterul curent există și este literă, cifră sau underscore
            id_str += self.current_char# Adăugăm caracterul curent la identificator
            self.advance()# Trecem la următorul caracter

        if id_str in KEYWORDS: # Verificăm dacă textul citit este un cuvânt cheie al limbajului
            token_type = KEYWORDS[id_str]# Luăm tipul tokenului asociat acelui cuvânt cheie


            if id_str == 'true':# Dacă textul citit este valoarea booleană true
                return Token(token_type, True)

            if id_str == 'false':
                return Token(token_type, False)

            return Token(token_type)# Pentru restul keyword-urilor returnăm doar tipul tokenului

        return Token(TT_IDENTIFIER, id_str)# Dacă nu este keyword, îl tratăm ca nume de variabilă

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
    
#Parser
# Parser
class Parser:
    def __init__(self, tokens):
        self.tokens = tokens
        self.index = 0

    def current(self):
        if self.index < len(self.tokens):
            return self.tokens[self.index]
        return None

    def advance(self):
        self.index += 1

    def parse(self):
        statements = []

        if self.current() is None or self.current().type != TT_MINILANG:
            return None, InvalidSyntaxError(None, None, "Programul trebuie sa inceapa cu 'minilang'")

        self.advance()

        while self.current() is not None:
            statement, error = self.statement()

            if error:
                return None, error

            statements.append(statement)

        return ProgramNode(statements), None

    def statement(self):
        token = self.current()

        if token is None:
            return None, InvalidSyntaxError(None, None, 'Se astepta o instructiune')

        if token.type in (TT_INT_TYPE, TT_FLOAT_TYPE, TT_BOOL_TYPE):
            return self.variable_declaration()

        if token.type == TT_IDENTIFIER:
            return self.assignment()

        if token.type == TT_PRINT:
            return self.print_statement()

        if token.type == TT_IF:
            return self.if_statement()

        if token.type == TT_WHILE:
            return self.while_statement()

        return None, InvalidSyntaxError(None, None, 'Instructiune invalida')

    def variable_declaration(self):
        type_token = self.current()
        self.advance()

        if self.current() is None or self.current().type != TT_IDENTIFIER:
            return None, InvalidSyntaxError(None, None, 'Se astepta numele variabilei')

        name_token = self.current()
        self.advance()

        if self.current() is None or self.current().type != TT_SEMI:
            return None, InvalidSyntaxError(None, None, "Se astepta ';'")

        self.advance()

        return VarDeclarationNode(type_token, name_token), None

    def assignment(self):
        name_token = self.current()
        self.advance()

        if self.current() is None or self.current().type != TT_EQ:
            return None, InvalidSyntaxError(None, None, "Se astepta '='")

        self.advance()

        value_node, error = self.expr()
        if error:
            return None, error

        if self.current() is None or self.current().type != TT_SEMI:
            return None, InvalidSyntaxError(None, None, "Se astepta ';'")

        self.advance()

        return VarAssignNode(name_token, value_node), None

    def print_statement(self):
        self.advance()

        if self.current() is None or self.current().type != TT_LPAREN:
            return None, InvalidSyntaxError(None, None, "Se astepta '(' dupa print")

        self.advance()

        value_node, error = self.expr()
        if error:
            return None, error

        if self.current() is None or self.current().type != TT_RPAREN:
            return None, InvalidSyntaxError(None, None, "Se astepta ')'")

        self.advance()

        if self.current() is None or self.current().type != TT_SEMI:
            return None, InvalidSyntaxError(None, None, "Se astepta ';'")

        self.advance()

        return PrintNode(value_node), None

    def if_statement(self):
        self.advance()

        if self.current() is None or self.current().type != TT_LPAREN:
            return None, InvalidSyntaxError(None, None, "Se astepta '(' dupa if")

        self.advance()

        condition_node, error = self.expr()
        if error:
            return None, error

        if self.current() is None or self.current().type != TT_RPAREN:
            return None, InvalidSyntaxError(None, None, "Se astepta ')' dupa conditia if")

        self.advance()

        body_node, error = self.block()
        if error:
            return None, error

        return IfNode(condition_node, body_node), None

    def while_statement(self):
        self.advance()

        if self.current() is None or self.current().type != TT_LPAREN:
            return None, InvalidSyntaxError(None, None, "Se astepta '(' dupa while")

        self.advance()

        condition_node, error = self.expr()
        if error:
            return None, error

        if self.current() is None or self.current().type != TT_RPAREN:
            return None, InvalidSyntaxError(None, None, "Se astepta ')' dupa conditia while")

        self.advance()

        body_node, error = self.block()
        if error:
            return None, error

        return WhileNode(condition_node, body_node), None

    def block(self):
        statements = []

        if self.current() is None or self.current().type != TT_LBRACE:
            return None, InvalidSyntaxError(None, None, "Se astepta '{'")

        self.advance()

        while self.current() is not None and self.current().type != TT_RBRACE:
            statement, error = self.statement()

            if error:
                return None, error

            statements.append(statement)

        if self.current() is None or self.current().type != TT_RBRACE:
            return None, InvalidSyntaxError(None, None, "Se astepta '}'")

        self.advance()

        return ProgramNode(statements), None

    def expr(self):
        return self.bin_op(self.and_expr, (TT_OR,))

    def and_expr(self):
        return self.bin_op(self.equality_expr, (TT_AND,))

    def equality_expr(self):
        return self.bin_op(self.comparison_expr, (TT_EE, TT_NE))

    def comparison_expr(self):
        return self.bin_op(self.arith_expr, (TT_LT, TT_GT, TT_LTE, TT_GTE))

    def arith_expr(self):
        return self.bin_op(self.term, (TT_PLUS, TT_MINUS))

    def term(self):
        return self.bin_op(self.factor, (TT_MUL, TT_DIV, TT_MOD))

    def factor(self):
        token = self.current()

        if token is None:
            return None, InvalidSyntaxError(None, None, 'Se astepta o expresie')

        if token.type in (TT_PLUS, TT_MINUS, TT_NOT):
            self.advance()
            node, error = self.factor()

            if error:
                return None, error

            return UnaryOpNode(token, node), None

        if token.type in (TT_INT_VALUE, TT_FLOAT_VALUE):
            self.advance()
            return NumberNode(token), None

        if token.type == TT_BOOL_VALUE:
            self.advance()
            return BoolNode(token), None

        if token.type == TT_IDENTIFIER:
            self.advance()
            return VarAccessNode(token), None

        if token.type == TT_LPAREN:
            self.advance()

            node, error = self.expr()
            if error:
                return None, error

            if self.current() is None or self.current().type != TT_RPAREN:
                return None, InvalidSyntaxError(None, None, "Se astepta ')'")

            self.advance()

            return node, None

        return None, InvalidSyntaxError(None, None, 'Se astepta numar, boolean, variabila sau paranteza')

    def bin_op(self, func, ops):
        left, error = func()
        if error:
            return None, error

        while self.current() is not None and self.current().type in ops:
            op_token = self.current()
            self.advance()

            right, error = func()
            if error:
                return None, error

            left = BinOpNode(left, op_token, right)

        return left, None
#

# Run
def run(text):
    lexer = Lexer(text)
    tokens, error = lexer.make_tokens()

    if error:
        return None, error

    parser = Parser(tokens)
    ast, error = parser.parse()

    if error:
        return None, error

    return ast, None