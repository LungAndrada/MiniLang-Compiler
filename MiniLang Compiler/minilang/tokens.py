TT_INT_VALUE = 'INT_VALUE'
TT_FLOAT_VALUE = 'FLOAT_VALUE'
TT_BOOL_VALUE = 'BOOL_VALUE'

TT_INT_TYPE = 'INT_TYPE'
TT_FLOAT_TYPE = 'FLOAT_TYPE'
TT_BOOL_TYPE = 'BOOL_TYPE'

TT_IDENTIFIER = 'IDENTIFIER'
TT_MINILANG = 'MINILANG'

TT_PLUS = 'PLUS'
TT_MINUS = 'MINUS'
TT_MUL = 'MUL'
TT_DIV = 'DIV'
TT_MOD = 'MOD'

TT_EQ = 'EQ' # =
TT_EE = 'EE' # ==
TT_NE = 'NE' # !=
TT_LT = 'LT' # <
TT_GT = 'GT' # >
TT_LTE = 'LTE' # <=
TT_GTE = 'GTE' # >=

TT_AND = 'AND'
TT_OR = 'OR'
TT_NOT = 'NOT'

TT_LPAREN = 'LPAREN'
TT_RPAREN = 'RPAREN'
TT_LBRACE = 'LBRACE'
TT_RBRACE = 'RBRACE'
TT_SEMI = 'SEMI'

TT_IF = 'IF'
TT_WHILE = 'WHILE'
TT_PRINT = 'PRINT'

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


class Token:
    def __init__(self, type_, value=None):
        self.type = type_
        self.value = value

    def __repr__(self):
        if self.value is not None:
            return f'{self.type}:{self.value}'
        return f'{self.type}'