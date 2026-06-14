from data_structures.node import Node


def lowest_common_ancestor(
    root: Node | None,
    value1: int,
    value2: int,
) -> int:
    if root is None:
        return None

    atual = root.get_value()

    if value1 < atual and value2 < atual:
        return lowest_common_ancestor(
            root.get_left_child(), value1, value2
        )

    elif value1 > atual and value2 > atual:
        return lowest_common_ancestor(
            root.get_right_child(), value1, value2
        )

    else:
        return atual
