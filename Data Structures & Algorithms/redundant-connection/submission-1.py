class Solution:
    def findRedundantConnection(self, edges: List[List[int]]) -> List[int]:
        par = {}
        size = {}
        def find(x):
            if x != par[x]:
                par[x] = find(par[x])
            return par[x]
        def union(x, y):
            if size[x] >= size[y]:
                par[y] = x
                size[x] += size[y]
            else:
                par[x] = y
                size[y] += size[x]
        #adaugare noduri in lista daca nu exista
        for edge in edges:
            a, b = edge[0], edge[1]
            if a not in par:
                par[a] = a
                size[a] = 1
            if b not in par:
                par[b] = b
                size[b] = 1

            pa, pb = find(a), find(b)
            if pa == pb:
                return edge
            union (pa, pb)

        