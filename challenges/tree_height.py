from data_structures.node import Node


def tree_height(root: Node | None) -> int:

    if root is None:
        return -1

    elif not root.get_left_child() and not root.get_right_child():
        return 0

    return 1 + max(
        tree_height(root.get_left_child()),
        tree_height(root.get_right_child())
    )
