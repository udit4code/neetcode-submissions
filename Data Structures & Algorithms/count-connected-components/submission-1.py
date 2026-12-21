class DisjointSetUnion:
    def __init__(self, n):
        self.__components = n
        self.__parent = [u for u in range(n)]
        self.__rank = [1] * n

    def find(self, u):
        if self.__parent[u] == u:
            return self.__parent[u]
        self.__parent[u] = self.find(self.__parent[u])
        return self.__parent[u]

    def make_union(self, u, v):
        p_u = self.find(u)
        p_v = self.find(v)
        if p_u != p_v:
            if self.__rank[p_u] < self.__rank[p_v]:
                self.__parent[p_u] = p_v
                self.__rank[p_v] += self.__rank[p_u]
            else:
                self.__parent[p_v] = p_u
                self.__rank[p_u] += self.__rank[p_v]
            self.__components -= 1
        
    def is_connected(self, u, v):
        return self.find(u) == self.find(v)

    def get_component_count(self):
        return self.__components

class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        dsu = DisjointSetUnion(n)
        for u, v in edges:
            if not dsu.is_connected(u, v):
                dsu.make_union(u, v)
        return dsu.get_component_count()
            
        