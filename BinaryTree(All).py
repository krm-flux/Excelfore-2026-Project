class TreeNode:
    def __init__(self,data):
        self.data = data
        self.left = None
        self.right = None

def is_full_tree(node):
    if node is None:
        return True
    if node.left is None and node.right is None:
        return True
    if node.left is not None and node.right is not None:
        return is_full_tree(node.left) and is_full_tree(node.right)
    return False

def find_left_depth(node):
    depth = 0
    while node:
        node = node.left
        depth += 1
    return depth

def check_perfect_recursive(node,target_depth,level=1):
    if node is None:
        return True
    if node.left is None and node.right is None:
        return target_depth == level
    if node.left is None or node.right is None:
        return False
    return check_perfect_recursive(node.left,target_depth,level+1) and check_perfect_recursive(node.right,target_depth,level+1)


from collections import deque
def is_complete_tree(node):
    if not node:
        return True

    queue = deque([node])
    empty_spot = False

    while queue:
        current=queue.popleft()
        if current is None:
            empty_spot = True
        else:
            if empty_spot:
                return False

            queue.append(current.left)
            queue.append(current.right)

    return True


if __name__ == "__main__": #not necessary
    root = TreeNode(1)
    root.left = TreeNode(2)
    root.right = TreeNode(3)
    root.left.left = TreeNode(4)
    root.left.right = TreeNode(5)
    root.right.left = TreeNode(6)

    print("Is it Full?    ", is_full_tree(root)) #code analysis

    print("Is it Complete?", is_complete_tree(root))

    print("Is it Perfect? ", check_perfect_recursive(root,1))