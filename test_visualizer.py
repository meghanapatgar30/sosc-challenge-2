from visualizer import get_list_visualization

code = """
numbers = [10, 20, 30]
"""

result = get_list_visualization(code)

print(result)

assert result[0]["name"] == "numbers"
assert result[0]["values"] == [10, 20, 30]
assert result[0]["valid_indices"] == [0, 1, 2]

print("All visualizer tests passed!")