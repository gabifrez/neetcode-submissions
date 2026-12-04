class Node:
    def __init__(self, total, left, right):
        self.total = total
        self.left = None
        self.right = None
        self.l = left
        self.r = right

class SegmentTree:
    def build(self, nums, left, right):
        if left == right:
            return Node(nums[left], left, right)
        
        m = (left + right) // 2
        root = Node(0, left, right)
        root.left = self.build(nums, left, m)
        root.right = self.build(nums, m+1, right)
        root.total = root.left.total + root.right.total
        return root

    def __init__(self, nums: List[int]):
        self.root = self.build(nums, 0, len(nums) - 1)
    
    def update(self, index: int, val: int) -> None:
        return self.update_helper(self.root, index, val)
    def update_helper(self, root, index, val):
        if root.l == root.r:
            root.total = val
            return
        m = (root.l + root.r) // 2
        if index <= m:
            self.update_helper(root.left, index, val)
        else:
            self.update_helper(root.right, index, val)
        root.total = root.left.total + root.right.total

    
    def query(self, L: int, R: int) -> int:
        return self.query_helper(self.root, L, R)
    def query_helper(self, root, L, R):
        if root.l == L and root.r == R:
            return root.total
        m = (root.l + root.r) // 2
        if R <= m:
            return self.query_helper(root.left, L, R)
        elif L > m:
            return self.query_helper(root.right, L, R)
        else:
            return self.query_helper(root.left, L, m) + self.query_helper(root.right, m+1, R)




