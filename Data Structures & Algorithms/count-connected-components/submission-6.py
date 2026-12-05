class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        reminder = n
        def find(node):
            if node != par[node]:
                par[node] = find(par[node])
            return par[node]
        def union(a, b):
            if size[a] > size[b]:
                par[b] = a
                size[a] += size[b]
                size[b] = 0
            else:
                par[a] = b
                size[b] += size[a]
                size[a] = 0
        par = {}
        size = {}
        for i in range(n):
            par[i] = i
            size[i] = 1
        for edge in edges:
            a, b = edge[0], edge[1]
            pa,pb = find(a), find(b)
            if pa != pb:
                reminder-=1
                union(pa, pb)
        return reminder

        

        