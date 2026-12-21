class DisjointSetUnion:
    def __init__(self, n):
        self.parent = [u for u in range(n)]
        self.rank = [1] * n

    def is_connected(self, u, v):
        return self.find(u) == self.find(v)

    def find(self, u):
        if self.parent[u] != u:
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


class Solution:
    def findRedundantConnection(self, edges: List[List[int]]) -> List[int]:
        n = len(edges)
        dsu = DisjointSetUnion(n)
        for u, v in edges:
            if dsu.is_connected(u - 1, v - 1):
                return [u, v]
            dsu.make_union(u - 1, v - 1)
        return [ ]
        