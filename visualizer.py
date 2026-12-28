
import ast


def get_list_visualization(source_code):
    """Find simple literal lists and their valid indices."""

    try:
        tree = ast.parse(source_code)
    except SyntaxError:
        return []

    visualizations = []

    for statement in tree.body:
        if (
            isinstance(statement, ast.Assign)
            and len(statement.targets) == 1
            and isinstance(statement.targets[0], ast.Name)
            and isinstance(statement.value, ast.List)
        ):
            name = statement.targets[0].id
            values = []

            for element in statement.value.elts:
                if isinstance(element, ast.Constant):
                    values.append(element.value)
                else:
                    values.append(ast.unparse(element))

            visualizations.append({
                "name": name,
                "values": values,
                "length": len(values),
                "valid_indices": list(range(len(values))),
            })

    return visualizations
