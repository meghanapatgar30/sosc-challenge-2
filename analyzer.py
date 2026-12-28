
import ast


def get_integer_index(slice_node):
    """Extract an integer index, including negative integers."""

    if isinstance(slice_node, ast.Constant):
        if type(slice_node.value) is int:
            return slice_node.value

    elif (
        isinstance(slice_node, ast.UnaryOp)
        and isinstance(slice_node.op, ast.USub)
        and isinstance(slice_node.operand, ast.Constant)
        and type(slice_node.operand.value) is int
    ):
        return -slice_node.operand.value

    return None


def analyze_code(source_code):
    findings = []
    known_lists = {}

    lines = source_code.splitlines()

    # Step 1: Parse the submitted Python code.
    try:
        tree = ast.parse(source_code)

    except SyntaxError as error:
        line_number = error.lineno or 1

        evidence = (
            lines[line_number - 1]
            if 0 < line_number <= len(lines)
            else ""
        )

        findings.append({
            "type": "syntax_error",
            "line": line_number,
            "severity": "critical",
            "message": error.msg,
            "evidence": evidence
        })

        return findings

    # Step 2: Inspect statements in source order.
    for statement in tree.body:

        # Remember simple literal list assignments.
        # Example: numbers = [10, 20, 30]
        if (
            isinstance(statement, ast.Assign)
            and len(statement.targets) == 1
            and isinstance(statement.targets[0], ast.Name)
            and isinstance(statement.value, ast.List)
        ):
            name = statement.targets[0].id
            known_lists[name] = len(statement.value.elts)

        # Step 3: Detect constant list indexing.
        for node in ast.walk(statement):

            if not isinstance(node, ast.Subscript):
                continue

            if not isinstance(node.value, ast.Name):
                continue

            list_name = node.value.id

            if list_name not in known_lists:
                continue

            index = get_integer_index(node.slice)

            if index is None:
                continue

            list_length = known_lists[list_name]

            # Valid indices range from -length to length - 1.
            if not (-list_length <= index < list_length):

                evidence = (
                    lines[node.lineno - 1]
                    if 0 < node.lineno <= len(lines)
                    else ""
                )

                findings.append({
                    "type": "index_error",
                    "line": node.lineno,
                    "severity": "warning",
                    "message": (
                        f"Index {index} is outside the valid range "
                        f"for list '{list_name}' of length {list_length}."
                    ),
                    "evidence": evidence
                })

    return findings


# Step 4: Automated tests.
if __name__ == "__main__":

    test_cases = [
        (
            "Valid index",
            "numbers = [10, 20, 30]\nprint(numbers[1])",
            0
        ),
        (
            "Positive out-of-range index",
            "numbers = [10, 20, 30]\nprint(numbers[5])",
            1
        ),
        (
            "Negative out-of-range index",
            "numbers = [10, 20, 30]\nprint(numbers[-4])",
            1
        ),
        (
            "Valid negative index",
            "numbers = [10, 20, 30]\nprint(numbers[-1])",
            0
        ),
        (
            "Syntax error",
            "numbers = [10, 20, 30\nprint(numbers)",
            1
        ),
        (
            "Empty list",
            "numbers = []\nprint(numbers[0])",
            1
        )
    ]

    for name, code, expected_count in test_cases:

        result = analyze_code(code)

        assert len(result) == expected_count, (
            f"{name} failed. Findings: {result}"
        )

        print(f"PASS: {name}")

    print("\nAll tests passed!")
