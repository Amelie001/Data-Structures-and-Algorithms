class Node:

    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None

def find_minimum(root):

    if root is None:
        return None

    while root.left is not None:
        root = root.left

    return root.data

root = Node(10)
root.left = Node(5)
root.right = Node(15)
root.left.left = Node(2)

print("Minimum value:", find_minimum(root))