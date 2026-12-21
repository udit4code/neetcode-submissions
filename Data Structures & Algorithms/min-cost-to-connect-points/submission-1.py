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
    def minCostConnectPoints(self, points: List[List[int]]) -> int:
        edges = [ ]
        n = len(points)
        for idx in range(0, n, 1):
            for jdx in range(idx + 1, n, 1):
                cost = abs(points[idx][0] - points[jdx][0]) + abs(points[idx][1] - points[jdx][1])
                edges.append((cost, idx, jdx))
        edges = sorted(edges)
        # print(f"edges : {edges}")
        result = 0
        dsu = DisjointSetUnion(n)
        for cost, u, v in edges:
            if not dsu.is_connected(u, v):
                dsu.make_union(u, v)
                result += cost
            
        return result