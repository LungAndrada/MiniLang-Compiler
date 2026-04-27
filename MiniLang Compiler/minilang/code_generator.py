class CodeGenerator:
    def generate(self, code):
        assembly = []

        for line in code:
            parts = line.split()

            if len(parts) == 3 and parts[1] == "=":
                assembly.append(f"mov rax, {parts[2]}")
                assembly.append(f"mov {parts[0]}, rax")

            elif len(parts) == 5 and parts[1] == "=":
                result = parts[0]
                left = parts[2]
                op = parts[3]
                right = parts[4]

                assembly.append(f"mov rax, {left}")

                if op == "PLUS":
                    assembly.append(f"add rax, {right}")
                elif op == "MINUS":
                    assembly.append(f"sub rax, {right}")
                elif op == "MUL":
                    assembly.append(f"imul rax, {right}")
                elif op == "DIV":
                    assembly.append(f"idiv {right}")
                elif op == "MOD":
                    assembly.append(f"idiv {right}")
                    assembly.append("mov rax, rdx")

                assembly.append(f"mov {result}, rax")

            elif len(parts) == 2 and parts[0] == "print":
                assembly.append(f"; print {parts[1]}")

        return assembly