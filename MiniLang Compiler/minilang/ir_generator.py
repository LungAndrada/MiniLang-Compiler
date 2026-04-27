from .ast_nodes import *


class IRGenerator:
    def __init__(self):
        self.code = []
        self.temp_count = 0

    def new_temp(self):
        self.temp_count += 1
        return f"t{self.temp_count}"

    def generate(self, node):
        if isinstance(node, ProgramNode):
            for statement in node.statements:
                self.generate(statement)
            return self.code

        if isinstance(node, VarDeclarationNode):
            return

        if isinstance(node, VarAssignNode):
            value = self.generate_expr(node.value_node)
            self.code.append(f"{node.name_token.value} = {value}")

        if isinstance(node, PrintNode):
            value = self.generate_expr(node.value_node)
            self.code.append(f"print {value}")

    def generate_expr(self, node):
        if isinstance(node, NumberNode):
            return str(node.token.value)

        if isinstance(node, BoolNode):
            return str(node.token.value).lower()

        if isinstance(node, VarAccessNode):
            return node.name_token.value

        if isinstance(node, BinOpNode):
            left = self.generate_expr(node.left_node)
            right = self.generate_expr(node.right_node)
            temp = self.new_temp()
            self.code.append(f"{temp} = {left} {node.op_token.type} {right}")
            return temp

        if isinstance(node, UnaryOpNode):
            value = self.generate_expr(node.node)
            temp = self.new_temp()
            self.code.append(f"{temp} = {node.op_token.type} {value}")
            return temp