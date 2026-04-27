class Optimizer:
    def optimize(self, code):
        optimized = []

        for line in code:
            line = line.strip()

            if line == "":
                continue

            parts = line.split()

            if len(parts) == 5 and parts[1] == "=":
                result = parts[0]
                left = parts[2]
                op = parts[3]
                right = parts[4]

                if left.isdigit() and right.isdigit():
                    left = int(left)
                    right = int(right)

                    if op == "PLUS":
                        optimized.append(f"{result} = {left + right}")
                        continue

                    if op == "MINUS":
                        optimized.append(f"{result} = {left - right}")
                        continue

                    if op == "MUL":
                        optimized.append(f"{result} = {left * right}")
                        continue

                    if op == "DIV" and right != 0:
                        optimized.append(f"{result} = {left / right}")
                        continue

            optimized.append(line)

        return optimized