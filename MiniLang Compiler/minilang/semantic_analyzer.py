from .ast_nodes import *
from .tokens import *


class SemanticError(Exception):
    def as_string(self):
        return f"Semantic Error: {self}" #apare eroare cand programul e scris corect dar gresit ca sens


class SemanticAnalyzer:
    def __init__(self):
        self.variables = {}

    def analyze(self, node):
        if isinstance(node, ProgramNode):
            for statement in node.statements:
                self.analyze(statement)

        elif isinstance(node, VarDeclarationNode):
            name = node.name_token.value
            var_type = node.type_token.type

            if name in self.variables:
                raise SemanticError(f"Variabila '{name}' este deja declarata")

            self.variables[name] = var_type

        elif isinstance(node, VarAssignNode):
            name = node.name_token.value

            if name not in self.variables:
                raise SemanticError(f"Variabila '{name}' nu a fost declarata")

            expected_type = self.variables[name]
            value_type = self.get_type(node.value_node)

            if expected_type != value_type:
                raise SemanticError(f"Tip incompatibil pentru variabila '{name}'")

        elif isinstance(node, PrintNode):
            self.get_type(node.value_node)

        elif isinstance(node, IfNode) or isinstance(node, WhileNode):
            condition_type = self.get_type(node.condition_node)

            if condition_type != TT_BOOL_TYPE:
                raise SemanticError("Conditia trebuie sa fie de tip bool")

            self.analyze(node.body_node)

    def get_type(self, node):
        if isinstance(node, NumberNode):
            if node.token.type == TT_INT_VALUE:
                return TT_INT_TYPE
            return TT_FLOAT_TYPE

        if isinstance(node, BoolNode):
            return TT_BOOL_TYPE

        if isinstance(node, VarAccessNode):
            name = node.name_token.value

            if name not in self.variables:
                raise SemanticError(f"Variabila '{name}' este folosita fara declarare")

            return self.variables[name]

        if isinstance(node, BinOpNode):
            left_type = self.get_type(node.left_node)
            right_type = self.get_type(node.right_node)
            op = node.op_token.type

            if op == TT_DIV and isinstance(node.right_node, NumberNode) and node.right_node.token.value == 0:
                raise SemanticError("Impartirea la zero nu este permisa")

            if op in (TT_PLUS, TT_MINUS, TT_MUL, TT_DIV, TT_MOD):
                if left_type != right_type:
                    raise SemanticError("Operator aritmetic folosit cu tipuri diferite")
                return left_type

            if op in (TT_LT, TT_GT, TT_LTE, TT_GTE, TT_EE, TT_NE):
                if left_type != right_type:
                    raise SemanticError("Comparatie intre tipuri diferite")
                return TT_BOOL_TYPE

            if op in (TT_AND, TT_OR):
                if left_type != TT_BOOL_TYPE or right_type != TT_BOOL_TYPE:
                    raise SemanticError("Operator logic folosit pe valori care nu sunt bool")
                return TT_BOOL_TYPE

        if isinstance(node, UnaryOpNode):
            return self.get_type(node.node)

        raise SemanticError("Expresie invalida")