class Node:
    def __init__(self, data):
        self.data = data
        self.left = self.right = None


def insert(root, x):
    if root is None:
        return Node(x)

    if x < root.data:
        root.left = insert(root.left, x)

    elif x > root.data:
        root.right = insert(root.right, x)

    return root


def display(root):
    if root:
        display(root.left)
        print(root.data, end=" ")
        display(root.right)


def height(root):
    if not root:
        return 0

    return 1 + max(height(root.left), height(root.right))


def minimum(root):
    while root.left:
        root = root.left

    return root.data


def search(root, x):
    if not root or root.data == x:
        return root

    if x < root.data:
        return search(root.left, x)
    else:
        return search(root.right, x)


def delete(root, x):
    if not root:
        return None

    if x < root.data:
        root.left = delete(root.left, x)

    elif x > root.data:
        root.right = delete(root.right, x)

    else:
        if not root.left:
            return root.right

        if not root.right:
            return root.left

        root.data = minimum(root.right)
        root.right = delete(root.right, root.data)

    return root


def swap(root):
    if root:
        root.left, root.right = root.right, root.left

        swap(root.left)
        swap(root.right)


root = None

for x in [50, 30, 70, 20, 40]:
    root = insert(root, x)

print("BST:", end=" ")
display(root)
print()

print("Longest path:", height(root))
print("Minimum value:", minimum(root))

print("Search 40:", "Found" if search(root, 40) else "Not Found")

root = insert(root, 25)
root = insert(root, 60)

print("After insertion:", end=" ")
display(root)
print()

root = delete(root, 70)

print("After deletion:", end=" ")
display(root)
print()

swap(root)

print("After swapping left and right:", end=" ")
display(root)
print()