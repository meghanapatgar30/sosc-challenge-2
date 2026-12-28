
import ast

source_code = """
numbers = [10, 20, 30]
print(numbers[5])
"""

tree = ast.parse(source_code)

print(ast.dump(tree, indent=4))

print("\n--- Detected list indexing ---")

for node in ast.walk(tree):
    if isinstance(node, ast.Subscript):
        print("Object:", ast.dump(node.value))
        print("Index:", ast.dump(node.slice))
        print("Line:", node.lineno)

        if isinstance(node.slice, ast.Constant):
            print("Constant index:", node.slice.value)
