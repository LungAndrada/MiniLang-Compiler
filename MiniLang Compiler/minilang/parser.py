from .tokens import *
from .errors import InvalidSyntaxError
from .ast_nodes import *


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
            return self.variable_declaration() #int x

        if token.type == TT_IDENTIFIER:
            return self.assignment() # x = 10 atribuire

        if token.type == TT_PRINT:
            return self.print_statement()

        if token.type == TT_IF:
            return self.if_statement()

        if token.type == TT_WHILE:
            return self.while_statement()

        return None, InvalidSyntaxError(None, None, 'Instructiune invalida')

    #declararea de variabile
    def variable_declaration(self):
        type_token = self.current()
        self.advance()

        if self.current() is None or self.current().type != TT_IDENTIFIER:
            return None, InvalidSyntaxError(None, None, 'Se astepta numele variabilei') # int ;

        name_token = self.current()
        self.advance()

        if self.current() is None or self.current().type != TT_SEMI:
            return None, InvalidSyntaxError(None, None, "Se astepta ';'")

        self.advance()

        return VarDeclarationNode(type_token, name_token), None
    #

    #Atribuiri de val catre variabile
    def assignment(self):
        name_token = self.current()
        self.advance()

        if self.current() is None or self.current().type != TT_EQ:
            return None, InvalidSyntaxError(None, None, "Se astepta '='")

        self.advance()

        value_node, error = self.expr() # se citeste exoresia din dreapta egalului
        if error:
            return None, error

        if self.current() is None or self.current().type != TT_SEMI:
            return None, InvalidSyntaxError(None, None, "Se astepta ';'")

        self.advance()

        return VarAssignNode(name_token, value_node), None #creaza un nod AST pt atribuire
    #

    #Functii predefinite: print
    def print_statement(self):
        self.advance()

        if self.current() is None or self.current().type != TT_LPAREN:
            return None, InvalidSyntaxError(None, None, "Se astepta '(' dupa print")

        self.advance()

        value_node, error = self.expr()# citeste expresia care trb afisata 
        if error:
            return None, error

        if self.current() is None or self.current().type != TT_RPAREN:
            return None, InvalidSyntaxError(None, None, "Se astepta ')'")

        self.advance()

        if self.current() is None or self.current().type != TT_SEMI:
            return None, InvalidSyntaxError(None, None, "Se astepta ';'")

        self.advance()

        return PrintNode(value_node), None
    #

    #Instructiuni de control if while
    def if_statement(self):
        self.advance()

        if self.current() is None or self.current().type != TT_LPAREN:
            return None, InvalidSyntaxError(None, None, "Se astepta '(' dupa if")

        self.advance()

        condition_node, error = self.expr() #citeste conditia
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
    #

    def block(self):
        statements = []

        if self.current() is None or self.current().type != TT_LBRACE:
            return None, InvalidSyntaxError(None, None, "Se astepta '{'")

        self.advance()

        while self.current() is not None and self.current().type != TT_RBRACE:
            statement, error = self.statement()#citeste pana la }

            if error:
                return None, error

            statements.append(statement) #adauga instr in lista codului

        if self.current() is None or self.current().type != TT_RBRACE:
            return None, InvalidSyntaxError(None, None, "Se astepta '}'")

        self.advance()

        return ProgramNode(statements), None
    

    #Expresii aritmetice si logice
    def expr(self):
        return self.bin_op(self.and_expr, (TT_OR,)) # OR

    def and_expr(self):
        return self.bin_op(self.equality_expr, (TT_AND,))

    def equality_expr(self):
        return self.bin_op(self.comparison_expr, (TT_EE, TT_NE)) # = si !=

    def comparison_expr(self):
        return self.bin_op(self.arith_expr, (TT_LT, TT_GT, TT_LTE, TT_GTE)) # <, >, <=, >=

    def arith_expr(self):
        return self.bin_op(self.term, (TT_PLUS, TT_MINUS))

    def term(self):
        return self.bin_op(self.factor, (TT_MUL, TT_DIV, TT_MOD))
    #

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