class UnionFind:
    
    def __init__(self, n: int):
        self.components = n
        self.parents = {}
        self.size = {}
        for i in range(n):
            self.parents[i] = i
            self.size[i] = 0

    def find(self, x: int) -> int:
        if x != self.parents[x]:
            self.parents[x] = self.find(self.parents[x])
        return self.parents[x]

    def isSameComponent(self, x: int, y: int) -> bool:
        return self.find(x) == self.find(y)


    def union(self, x: int, y: int) -> bool:
        if self.isSameComponent(x,y):
            return False
        self.components-=1

        p1, p2 = self.find(x), self.find(y)
        if self.size[p1] > self.size[p2]:
            self.size[p1] += self.size[p2]
            self.size[p2] = 0
            self.parents[p2] = p1
        elif self.size[p1] < self.size[p2]:
            self.parents[p1] = p2
            self.size[p2] += self.size[p1]
            self.size[p1] = 0
        else:
            self.parents[p2] = p1 
            self.size[p1] += self.size[p2]
            self.size[p2] = 0
        return True

    def getNumComponents(self) -> int:
        return self.components

