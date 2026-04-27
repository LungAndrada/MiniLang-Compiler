from dataclasses import dataclass


@dataclass
class ProgramNode:
    statements: list


@dataclass
class VarDeclarationNode:
    type_token: object
    name_token: object


@dataclass
class VarAssignNode:
    name_token: object
    value_node: object


@dataclass
class PrintNode:
    value_node: object


@dataclass
class IfNode:
    condition_node: object
    body_node: object


@dataclass
class WhileNode:
    condition_node: object
    body_node: object


@dataclass
class NumberNode:
    token: object


@dataclass
class BoolNode:
    token: object


@dataclass
class VarAccessNode:
    name_token: object


@dataclass
class BinOpNode:
    left_node: object
    op_token: object
    right_node: object


@dataclass
class UnaryOpNode:
    op_token: object
    node: object