class DisjointSetUnion:
    def __init__(self, n):
        self.components = n
        self.parent = [u for u in range(n)]
        self.rank = [1] * n

    def find(self, u):
        if self.parent[u] == u:
            return self.parent[u]
        self.parent[u] = self.find(self.parent[u])
        return self.parent[u]

    def make_union(self, u, v):
        p_u = self.find(u)
        p_v = self.find(v)
        if p_u != p_v:
            if self.rank[p_u] < self.rank[p_v]:
                self.parent[p_u] = p_v
                self.rank[p_v] += self.rank[p_u]
            else:
                self.parent[p_v] = p_u
                self.rank[p_u] += self.rank[p_v]
            self.components -= 1
        
    def is_connected(self, u, v):
        return self.find(u) == self.find(v)

class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        dsu = DisjointSetUnion(n)
        for u, v in edges:
            if not dsu.is_connected(u, v):
                dsu.make_union(u, v)
        return dsu.components
            
        