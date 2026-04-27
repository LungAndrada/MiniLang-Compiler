from .lexer import Lexer
from .parser import Parser
from .semantic_analyzer import SemanticAnalyzer
from .ir_generator import IRGenerator
from .optimizer import Optimizer
from .code_generator import CodeGenerator


def run(text):
    result = "COD SURSĂ:\n"
    result += text

    lexer = Lexer(text)
    tokens, error = lexer.make_tokens()
    if error:
        return None, error

    result += "\n\n1. ANALIZĂ LEXICALĂ (TOKENS):\n"
    result += str(tokens)

    parser = Parser(tokens)
    ast, error = parser.parse()
    if error:
        return None, error

    result += "\n\n2. ANALIZĂ SINTACTICĂ (AST):\n"
    result += str(ast)

    semantic = SemanticAnalyzer()
    try:
        semantic.analyze(ast)
        result += "\n\n3. ANALIZĂ SEMANTICĂ:\n"
        result += "Program corect semantic"
    except Exception as e:
        return None, e

    ir = IRGenerator()
    code = ir.generate(ast)

    result += "\n\n4. COD INTERMEDIAR (IR):\n"
    result += "\n".join(code)

    optimizer = Optimizer()
    optimized_code = optimizer.optimize(code)

    result += "\n\n5. COD DUPĂ OPTIMIZARE:\n"
    result += "\n".join(optimized_code)

    generator = CodeGenerator()
    assembly = generator.generate(optimized_code)

    result += "\n\n6. COD ASSEMBLY GENERAT:\n"
    result += "\n".join(assembly)

    return result, None