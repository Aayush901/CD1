# Node class
class Node:
    def __init__(self, value, left=None, right=None):
        self.value = value
        self.left = left
        self.right = right


# Code Generator class
class CodeGenerator:
    def __init__(self):
        self.instructions = []
        self.temp_count = 0

    def new_temp(self):
        temp = f"R{self.temp_count}"
        self.temp_count += 1
        return temp

    def generate(self, node):
        if node is None:
            return None

        # Leaf node (operand)
        if node.left is None and node.right is None:
            return node.value

        # Generate code for left and right subtree
        left = self.generate(node.left)
        right = self.generate(node.right)

        temp = self.new_temp()

        # Generate instruction
        if node.value == '+':
            self.instructions.append(f"ADD {temp}, {left}, {right}")

        elif node.value == '-':
            self.instructions.append(f"SUB {temp}, {left}, {right}")

        elif node.value == '*':
            self.instructions.append(f"MUL {temp}, {left}, {right}")

        elif node.value == '/':
            self.instructions.append(f"DIV {temp}, {left}, {right}")

        return temp


# Example AST for expression: a + b * c
root = Node(
    '+',
    Node('a'),
    Node('*', Node('b'), Node('c'))
)

cg = CodeGenerator()
cg.generate(root)

print("Generated Machine Code:")

for instr in cg.instructions:
    print(instr)