class AVLNode:
    def __init__(self, key):
        self.key = key
        self.left = None
        self.right = None
        self.height = 1


class AVLTree:
    def __init__(self):
        self.root = None

    def height(self, node):
        return node.height if node else 0

    def balance_factor(self, node):
        return self.height(node.left) - self.height(node.right)

    def update_height(self, node):
        node.height = 1 + max(self.height(node.left), self.height(node.right))

    def rotate_right(self, y):
        x = y.left
        T2 = x.right
        x.right = y
        y.left = T2
        self.update_height(y)
        self.update_height(x)
        
        return x

    def rotate_left(self, x):
        y = x.right
        T2 = y.left
        y.left = x
        x.right = T2
        self.update_height(x)
        self.update_height(y)

        return y

    def balance(self, node):
        if not node:

            return node
        self.update_height(node)
        bf = self.balance_factor(node)

        if bf > 1 and self.balance_factor(node.left) >= 0:
            return self.rotate_right(node)
        if bf > 1 and self.balance_factor(node.left) < 0:
            node.left = self.rotate_left(node.left)

            return self.rotate_right(node)
        if bf < -1 and self.balance_factor(node.right) <= 0:

            return self.rotate_left(node)
        if bf < -1 and self.balance_factor(node.right) > 0:
            node.right = self.rotate_right(node.right)

            return self.rotate_left(node)
        
        return node

    def insert(self, key):
        ops = [0]
        self.root = self._insert(self.root, key, ops)

        return ops[0]

    def _insert(self, node, key, ops):
        ops[0] += 1

        if not node:

            return AVLNode(key)
        if key < node.key:
            node.left = self._insert(node.left, key, ops)
        elif key > node.key:
            node.right = self._insert(node.right, key, ops)
        else:
            ops[0] -= 1

            return node
        
        node = self.balance(node)

        return node

    def search(self, key):
        ops = [0]
        found = self._search(self.root, key, ops)

        return found, ops[0]

    def _search(self, node, key, ops):
        ops[0] += 1

        if not node:
            return False
        
        if key == node.key:
            return True
        
        elif key < node.key:
            return self._search(node.left, key, ops)
        
        else:
            return self._search(node.right, key, ops)

    def delete(self, key):
        ops = [0]
        self.root = self._delete(self.root, key, ops)

        return ops[0]

    def _delete(self, node, key, ops):
        ops[0] += 1

        if not node:
            return None
        
        if key < node.key:
            node.left = self._delete(node.left, key, ops)
        elif key > node.key:
            node.right = self._delete(node.right, key, ops)
        else:
            if not node.left:

                return node.right
            elif not node.right:
                
                return node.left
            
            temp = self._min_node(node.right, ops)
            node.key = temp.key
            node.right = self._delete(node.right, temp.key, ops)

        node = self.balance(node)

        return node

    def _min_node(self, node, ops):
        ops[0] += 1
        current = node

        while current.left:
            ops[0] += 1
            current = current.left

        return current
    