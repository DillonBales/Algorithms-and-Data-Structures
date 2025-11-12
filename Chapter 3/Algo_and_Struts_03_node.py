from typing import Any, Union

class Node:
    """The node class"""

    def __init__(self, node_data: Any, next_node: Union["Node", None] = None) -> None:
        """Create new node"""
        self.data = node_data
        self.next: Union["Node", None] = None

    def __str__(self) -> str:
        """String"""
        return str(self.data)

