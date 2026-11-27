r"""
Assessment 3.6: DFS Methods in Tree
Based on Assessment 3.5 (name used: JUAREZ)

Tree (letters placed level by level, left to right):

            J
          /   \
         U     A
        / \   /
       R   E Z
"""


class Node:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None


def build_tree():
    root = Node("J")
    root.left = Node("U")
    root.right = Node("A")
    root.left.left = Node("R")
    root.left.right = Node("E")
    root.right.left = Node("Z")
    return root


def preorder(node, result):
    """Root -> Left -> Right"""
    if node is not None:
        result.append(node.data)
        preorder(node.left, result)
        preorder(node.right, result)


def inorder(node, result):
    """Left -> Root -> Right"""
    if node is not None:
        inorder(node.left, result)
        result.append(node.data)
        inorder(node.right, result)


def postorder(node, result):
    """Left -> Right -> Root"""
    if node is not None:
        postorder(node.left, result)
        postorder(node.right, result)
        result.append(node.data)


if __name__ == "__main__":
    root = build_tree()

    pre, ino, post = [], [], []
    preorder(root, pre)
    inorder(root, ino)
    postorder(root, post)

    print("Preorder :", " -> ".join(pre))
    print("Inorder  :", " -> ".join(ino))
    print("Postorder:", " -> ".join(post))
